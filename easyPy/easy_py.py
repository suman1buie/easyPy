import socket
import json
from urls import pattern_list


class EasyPY():
    def __init__(self, port = 8080, host = "0.0.0.0"):
        self.port = port
        self.host = host

    def __get_request_metadata(self, request_data):
        req_metadata = request_data.split("\r")
        data = req_metadata[0].split()
        resp = {"type":data[0], "endpoint" :data[1], "body":{}}

        if data[0] in {"POST", "PUT", "PATCH"}:
            try:
                resp["body"] = json.loads(req_metadata[-1].replace("/n",""))
            except:
                pass
        return resp

    def run(self, *args, **kwds):
        server_sok = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_sok.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_sok.bind(
            (self.host, self.port)
        )
        server_sok.listen(5)
        print(f"Server listening on port {self.port} ....")

        while True:
            client_socket, _ = server_sok.accept()
            data = client_socket.recv(1024).decode()

            req_data = self.__get_request_metadata(data)

            resp = pattern_list[0]["func"]()
            client_socket.sendall(resp)
            client_socket.close()
