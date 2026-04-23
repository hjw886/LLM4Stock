import socket
import threading

def forward_data(source, destination):
    """Forward data between two sockets"""
    while True:
        try:
            data = source.recv(4096)
            if not data:
                break
            destination.sendall(data)
        except Exception as e:
            break
    source.close()
    destination.close()

def handle_client(client_socket, target_host, target_port):
    """Handle incoming client connections"""
    try:
        # Connect to the target server
        target_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        target_socket.connect((target_host, target_port))
        
        # Start forwarding threads
        client_to_target = threading.Thread(
            target=forward_data, 
            args=(client_socket, target_socket)
        )
        target_to_client = threading.Thread(
            target=forward_data, 
            args=(target_socket, client_socket)
        )
        
        client_to_target.start()
        target_to_client.start()
        
        client_to_target.join()
        target_to_client.join()
        
    except Exception as e:
        print(f"Error: {e}")
        client_socket.close()

def main():
    """Main function"""
    # Configuration
    listen_host = '0.0.0.0'  # Listen on all interfaces
    listen_port = 8000       # Public port
    target_host = '127.0.0.1'  # Local Flask server
    target_port = 5000        # Flask default port
    
    # Create server socket
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((listen_host, listen_port))
    server.listen(5)
    
    print(f"Port forwarder started: {listen_host}:{listen_port} -> {target_host}:{target_port}")
    print(f"Access your Flask app at: http://{socket.gethostbyname(socket.gethostname())}:{listen_port}")
    
    try:
        while True:
            client_socket, client_address = server.accept()
            print(f"New connection from: {client_address}")
            
            # Handle each client in a new thread
            client_thread = threading.Thread(
                target=handle_client, 
                args=(client_socket, target_host, target_port)
            )
            client_thread.daemon = True
            client_thread.start()
    except KeyboardInterrupt:
        print("Shutting down...")
    finally:
        server.close()

if __name__ == "__main__":
    main()