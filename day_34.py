ep={112:45,133:49,144:50,155:51,166:52,177:53,188:54,199:55,210:56,221:57,232:58,243:59,254:60}
ep2={365:61,376:62,387:63,398:64,409:65,420:66,431:67,442:68,453:69,464:70,475:71,486:72}

ep.update(ep2) # updates the dictionary ep with the key-value pairs from the dictionary ep2. If there are any duplicate keys, the values from ep2 will overwrite the values from ep. After this operation, thedictionary ep will contain all the key-value pairs from both dictionaries. The output will be {112: 45, 133: 49, 144: 50, 155: 51, 166: 52, 177: 53, 188: 54,199: 55, 210: 56, 221: 57, 232:
print(ep) # prints the updated dictionary ep after merging with ep2. The output will be {112: 45, 133: 49, 144: 50, 155: 51, 166: 52, 177: 53, 188: 54,199: 55, 210: 56, 221: 57, 232: 58,243: 59,254: 60,365: 61,376: 62,387: 63,398: 64,409: 65,420: 66,431: 67,442: 68,453: 69,464: 70,475: 71,486: 72} which shows all the key-value pairs from both dictionaries.

# ep.clear() # removes all key-value pairs from the dictionary ep, leaving it empty. After this operation, the dictionary ep will be {}.
print(ep) # prints the empty dictionary ep after clearing all key-value pairs. The output will be {} which indicates that the dictionary is now empty.

ep.pop(112) # removes the key-value pair with the key 112 from the dictionary ep and returns the value associated with that key. If the key 112 is not present in the dictionary, it will raise a KeyError. After this operation, the dictionary ep will no longer contain the key-value pair with the key 112.
print(ep) # prints the updated dictionary ep after removing the key-value pair with the key 112. The output will be {133: 49, 144: 50, 155: 51, 166: 52, 177: 53, 188: 54,199: 55, 210: 56, 221: 57, 232: 58,243: 59,254: 60,365: 61,376: 62,387: 63,398: 64,409: 65,420: 66,431: 67,442: 68,453: 69,464: 70,475: 71,486: 72} which shows all the key-value pairs except for the one with the key 112 that has been removed.

