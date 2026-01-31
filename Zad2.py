class BST:
    def __init__(this):
        this.root = None

    def add(this, key):
        newNode = {
            'key': key,
            'left': None,
            'right': None
        }

        if this.root is None:
            this.root = newNode
            return True

        current = this.root
        while True:
            if key == current['key']:
                return False

            if key < current['key']:
                if current['left'] is None:
                    current['left'] = newNode
                    return True
                current = current['left']
                
            else:
                if current['right'] is None:
                    current['right'] = newNode
                    return True
                current = current['right']

    def contains(this, key):
        node = this.root
        while node is not None:
            if key == node['key']:
                return True
            elif key < node['key']:
                node = node['left']
            else:
                node = node['right']
        return False
