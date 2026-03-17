def find_by_location(data, location):

    result = data[data["location"].str.lower() == location.lower()]

    return result