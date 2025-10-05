import hashlib
import json
import time

# Block class
class Block:
    def __init__(self, index, votes, timestamp, previous_hash):  # <-- double underscores
        self.index = index
        self.votes = votes
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "votes": self.votes,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash
        }, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()


# Blockchain class
class Blockchain:
    def __init__(self):  # <-- double underscores
        self.chain = [self.create_genesis_block()]
        self.voters = set()

    def create_genesis_block(self):
        return Block(0, [], time.time(), "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, votes):
        previous_hash = self.get_latest_block().hash
        new_block = Block(len(self.chain), votes, time.time(), previous_hash)
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            if current.hash != current.calculate_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
        return True


# Voting logic
class VotingSystem:
    def __init__(self):  # <-- double underscores
        self.blockchain = Blockchain()
        self.candidates = ["Alice", "Bob", "Charlie"]

    def cast_vote(self, voter_id, candidate):
        if voter_id in self.blockchain.voters:
            print(f"Voter {voter_id} has already voted!")
            return
        if candidate not in self.candidates:
            print("Invalid candidate!")
            return
        self.blockchain.add_block([{voter_id: candidate}])
        self.blockchain.voters.add(voter_id)
        print(f"Vote cast for {candidate} by {voter_id}!")

    def show_results(self):
        results = {candidate: 0 for candidate in self.candidates}
        for block in self.blockchain.chain[1:]:  # Skip genesis block
            for vote in block.votes:
                for candidate in vote.values():
                    results[candidate] += 1
        print("\nVoting Results:")
        for candidate, count in results.items():
            print(f"{candidate}: {count} votes")


# Demo
if __name__ == "__main__":
    voting_system = VotingSystem()

    # Cast some votes
    voting_system.cast_vote("Voter1", "Alice")
    voting_system.cast_vote("Voter2", "Bob")
    voting_system.cast_vote("Voter3", "Alice")
    voting_system.cast_vote("Voter1", "Charlie")  # Duplicate vote

    # Show results
    voting_system.show_results()

    # Check blockchain validity
    print("\nIs blockchain valid?", voting_system.blockchain.is_chain_valid())

