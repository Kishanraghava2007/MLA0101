
environment = {
    'A': 'Safe',
    'B': 'Unknown',
    'C': 'Obstacle',
    'D': 'Safe'
}

agent = 'A'

print("Agent starts at:", agent)

for location in environment:
    if environment[location] == 'Unknown':
        print("Observing location:", location)
        environment[location] = 'Safe'

    if environment[location] == 'Safe':
        print("Moving to", location)

    else:
        print("Obstacle detected at", location)

print("Search completed")
