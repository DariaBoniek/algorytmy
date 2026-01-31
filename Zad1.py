class LinkedList:
    def __init__(this):
        this.first = None

    def AddFirst(this, data):
        this.first = {
            'data': data,
            'next': this.first
        }

    def RemoveFirst(this):
        oldNode = this.first
        if oldNode is None:
            return None
        this.first = oldNode['next']
        return oldNode['data']

    def AddLast(this, data):
        newNode = {
            'data': data,
            'next': None
        }

        if this.first is None:
            this.first = newNode
            return

        current = this.first
        while current['next'] is not None:
            current = current['next']

        current['next'] = newNode

