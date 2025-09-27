def print_message(msg):
    print(msg)

# Read transcript.txt into a variable
with open('transcript.txt', 'r') as file:
    transcript = file.read()

message = "hello ai coding world"
for i in range(10):
    print_message(message)
