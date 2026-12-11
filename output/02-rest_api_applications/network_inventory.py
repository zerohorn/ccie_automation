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
search_parser.add_argument("searchstring")
search_parser.add_argument("device_type", choices=("switch", "router", "firewall"))

delete_parser = search_parser.copy()
delete_parser.remove_argument("searchstring")
delete_parser.add_argument("hostname")

add_parser = search_parser.copy()
add_parser.remove_argument("searchstring")
add_parser.add_argument("hostname", required=True)
add_parser.replace_argument("device_type", choices=("switch", "router", "firewall"), required=True)

@api.route('/network/inventory')
class network_inventory(Resource):
    @api.expect(search_parser)
    def get(self):
        results = []
        args = search_parser.parse_args()
        if args["searchstring"] == None or args["device_type"] == None:
            print("Return full inventory because hostname or type was not provided")
            results = inventory
        else:    
            for k,v in inventory.items(): 
                print(f"Checking hostname: {k}, value: {v}")
                if args["searchstring"] in k:
                    print(f"Match on {args['searchstring']} in {k}")
                    match = {
                        "hostname": k,
                        "type": v
                    }
                    results.append(match)
        return results

    @api.expect(delete_parser)
    def delete(self):
        args = delete_parser.parse_args()
        if args["hostname"] != None:
            for k,v in inventory.items(): 
                print(f"Checking hostname: {k}, value: {v}")
                if args["hostname"] == k:
                    print(f"Deleting {args['hostname']}")
                    inventory.pop("hostname")
                    inventory.pop("type")

            return 204
        elif args["device_type"] != None:
            for k,v in inventory.items(): 
                print(f"Checking hostname: {k}, value: {v}")
                if args["device_type"] in k:
                    print(f"Deleting {args['hostname']}")
                    inventory.pop("hostname")
                    inventory.pop("type")
            return 204
        else:
            print("No matches found to delete")
            return 304
        ## Need to fix loging in if elif else to return 304 

    @api.expect(add_parser)
    def post(self):
        args = add_parser.parse_args()
        print(type(inventory))
        print(inventory)
        dict(inventory, f"{args['hostname']}={args['device_type']}")
        return 201
    ## Need to finish code to add to inventory


if __name__ == '__main__':
    app.run(debug=True, port=4999)

