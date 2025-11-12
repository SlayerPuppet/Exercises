import sys

# Check if the filename is provided
if len(sys.argv) < 2:
    print("Error: Please provide a filename as a command-line argument.")
    sys.exit(1) 

# Get the filename
filename = sys.argv[1]
print(f"Reading from file: {filename}")

try:
    with open(filename, 'r') as f:
        n_line = f.readline()
        if not n_line:
            print("Error: File is empty.")
            sys.exit(1)
            
        n = int(n_line.strip())
        print(f"Number of vertices: {n}")


        # Create a adjacency list representation of the graph
        graph = [[] for _ in range(n)]

        print("Edges:")
        for line in f:
            # Skip blank lines
            if not line.strip():
                continue
                
            # Turns the string "0 1" into a list of strings ['0', '1']
            parts = line.strip().split()
            
            # Convert both parts to integers
            s, t = map(int, parts)
            
            # Add edge to the graph
            graph[s].append(t)

            # Print out edge (s, t)
            print(f"  Source: {s}, Target: {t}")
        
        # Print the adjacency list
        print(f"Adjacency list:\n{graph}")

        # Calculate the out-degrees
        out_degrees = [len(edges) for edges in graph]
        print(f"Out-degrees: {out_degrees}")

        # Find the maximum out-degree
        max_out_degree = max(out_degrees) if out_degrees else 0
        print(f"Maximum out-degree: {max_out_degree}")

        # Find all vertices with the maximum out-degree
        for vertex, degree in enumerate(out_degrees):
            if degree == max_out_degree:
                print(f"Vertex with maximum out-degree: {vertex} (Out-degree: {degree})")
        

except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found.")
except ValueError:
    print("Error: The file format is incorrect. Ensure all lines contain valid integers.")