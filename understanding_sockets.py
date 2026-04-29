import socket

# create socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# bind to localhost:8080
s.bind(("127.0.0.1", 8080))

# listen for connections
s.listen(1)

print("Server running on port 8080")

while True:
    # accept connection
    conn, addr = s.accept()
    print("Connected:", addr)

    # receive raw bytes
    data = conn.recv(1024)

    if not data:
        conn.close()
        continue

    # convert to string
    text = data.decode()

    print("RAW REQUEST:")
    print(text)

    # manually find first line
    lines = text.split("\r\n")
    first_line = lines[0]

    parts = first_line.split(" ")

    method = parts[0]
    path = parts[1]

    # default response
    body = ""
    status = "200 OK"
    content_type = "text/plain"

    # routing
    if path == "/":
        body = "<h1>Home Page</h1>"
        content_type = "text/html"

    elif path == "/json":
        body = '{"msg":"hello","type":"json"}'
        content_type = "application/json"

    else:
        status = "404 Not Found"
        body = "Not Found"

    # build response manually
    response = ""
    response += "HTTP/1.1 " + status + "\r\n"
    response += "Content-Type: " + content_type + "\r\n"
    response += "Content-Length: " + str(len(body)) + "\r\n"
    response += "\r\n"
    response += body

    # convert to bytes
    response_bytes = response.encode()

    # send response
    conn.send(response_bytes)

    # close connection
    conn.close()
