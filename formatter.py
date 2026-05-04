def format_cmd(msg):
    words = msg.split()

    value = None
    cmd = words[0]
    for i in range(1, len(words)):
        if words[i].startswith("--") and i + 1 < len(words):
            value = words[i + 1]
            break
    return cmd, value
