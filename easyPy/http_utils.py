import json

def render_html(path: str):
    try:
        with open(path) as f:
            file = f.read()
            response = "HTTP/1.1 200 OK\r\n" + file
            return response.encode()
    except Exception as e:
        resp = "HTTP/1.1 404 OK\r\n" + str(e)
        return resp.encode()


def response(josn_data: json) -> bytes:
    try:
        resp = "HTTP/1.1 200 OK\r\n" + json.dumps(josn_data)
        return resp.encode()
    except Exception as e:
        resp = "HTTP/1.1 404 OK\r\n" + str(e)
        return resp.encode()
