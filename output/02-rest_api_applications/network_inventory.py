from flask import Flask
from flask_restx import Resource, Api, reqparse

inventory = {
    "R1": "router",
    "R2": "router",
    "NexusSwitch": "switch"
}

app = Flask(__name__)
api = Api(app, doc='/doc')

search_parser = reqparse.RequestParser()
search_parser.add_argument("hostname")
search_parser.add_argument("device_type", choices=("switch", "router", "firewall"))

delete_parser = search_parser.copy()

add_parser = search_parser.copy()
add_parser.add_argument("hostname", required=True)
add_parser.replace_argument("device_type", choices=("switch", "router", "firewall"), required=True)


@api.route('/network/inventory')
class network_inventory(Resource):
    @api.expect(search_parser)
    def get(self):
        args = search_parser.parse_args()
        if args["hostname"]:
            matched_inventory = {}
            for k,v in inventory.items(): 
                if args["hostname"] in k:
                    print(f"Match on {args['hostname']} in {k}")
                    matched_inventory[k] = v
            return matched_inventory, 200
        elif args["device_type"]:
            matched_inventory = {}
            for k,v in inventory.items(): 
                if args["device_type"] in v:
                    print(f"Match on {args['device_type']} in {k}")
                    matched_inventory[k] = v
            return matched_inventory, 200
        else:
            return inventory, 200


    @api.expect(delete_parser)
    def delete(self):
        args = delete_parser.parse_args()
        records_to_delete = []
        for k,v in inventory.items(): 
            if args["hostname"] == k:
                records_to_delete.append(k)
            elif args["device_type"] == v:
                records_to_delete.append(k)
        if len(records_to_delete) > 0:
            for hostname in records_to_delete:
                inventory.pop(hostname)
                return "", 204
            else:
                return "", 404
    

    @api.expect(add_parser)
    def post(self):
        args = add_parser.parse_args()
        inventory[args['hostname']] = args['device_type']
        return 201


if __name__ == '__main__':
    app.run(debug=True, port=4999)

