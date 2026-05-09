import hashlib
import datetime

class Block:
    def __init__(self, index, timestamp, vote, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.vote = vote
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        data = str(self.index) + str(self.timestamp) + self.vote + self.previous_hash
        return hashlib.sha256(data.encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, str(datetime.datetime.now()), "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, vote):
        prev_block = self.get_latest_block()
        new_block = Block(len(self.chain), str(datetime.datetime.now()), vote, prev_block.hash)
        self.chain.append(new_block)