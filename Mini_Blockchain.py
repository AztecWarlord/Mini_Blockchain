# Welcome to your project!  # Intro message from the template.
# Start coding below  # Template hint to begin implementation.
# (spacing)  # Visual separator between header and imports.
import hashlib as hasher  # Import SHA-256 hashing and alias module name as hasher.
import datetime as date  # Import datetime utilities and alias module name as date.
import json  # Import JSON serializer for deterministic transaction encoding.
# (spacing)  # Visual separator before the first section.
# Transaction  # Section label for transaction-related code.
# (spacing)  # Visual separator before class definition.
class Transaction:  # Define a transaction record type.
    def __init__(self, sender, recipient, amount, timestamp):  # Initialize transaction fields.
        self.sender = sender  # Store sender wallet/address name.
        self.recipient = recipient  # Store recipient wallet/address name.
        self.amount = amount  # Store transferred amount.
        self.timestamp = timestamp  # Store creation time for the transaction.
# (spacing)  # Visual separator between methods.
    def to_dict(self):  # Convert transaction object into plain dictionary form.
        return {  # Return a dict suitable for JSON serialization.
            "sender": self.sender,  # Include sender in serialized payload.
            "recipient": self.recipient,  # Include recipient in serialized payload.
            "amount": self.amount,  # Include amount in serialized payload.
            "timestamp": str(self.timestamp),  # Convert timestamp to string for stable serialization.
        }  # End of returned transaction dictionary.
# (spacing)  # Visual separator between methods.
    def __repr__(self):  # Define developer-friendly string representation of transaction.
        return f"{self.sender} -> {self.recipient}: {self.amount} {self.timestamp} BLC"  # Format transaction summary text.
# Define what a blockcoin block is  # Section comment introducing Block class.
class Block:  # Define blockchain block structure.
    def __init__(self, index, timestamp, transactions, previous_hash, nonce=0):  # Initialize block with metadata and payload.
        self.index = index  # Store block height/index in chain.
        self.timestamp = timestamp  # Store block creation time.
        self.transactions = transactions  # Store transactions included in this block.
        self.previous_hash = previous_hash  # Store hash pointer to previous block.
        self.nonce = nonce  # Store nonce used for proof-of-work.
        self.hash = self.hash_block()  # Compute and store current block hash.
# (spacing)  # Visual separator between methods.
    def hash_block(self):  # Compute SHA-256 digest of block content.
        sha = hasher.sha256()  # Create new SHA-256 hasher instance.
        tx_data = json.dumps([tx.to_dict() for tx in self.transactions], sort_keys=True)  # Serialize transactions deterministically.
        block_string = (  # Build canonical string of block data to hash.
                str(self.index)  # Add block index to hash input.
                + str(self.timestamp)  # Add block timestamp to hash input.
                + tx_data  # Add serialized transactions to hash input.
                + str(self.previous_hash)  # Add previous hash link to hash input.
                + str(self.nonce)  # Add nonce to hash input.
        )  # Finish block string assembly.
        sha.update(block_string.encode('utf-8'))  # Feed UTF-8 encoded block string into hasher.
        return sha.hexdigest()  # Return hexadecimal SHA-256 digest.
    def __repr__(self):  # Define developer-friendly block string representation.
        return (  # Return multi-line summary string for block contents.
            f'Block #{self.index} | nonce={self.nonce}\n'  # First line: index and nonce.
            f'  Transactions    : {self.transactions}\n'  # Second line: transaction list.
            f'  Hash            : {self.hash}\n'  # Third line: current block hash.
            f'  Previous Hash   : {self.previous_hash}\n'  # Fourth line: parent hash link.
        )  # End of returned block summary string.
# (spacing)  # Visual separator before blockchain section.
# Blockchain  # Section label for blockchain manager class.
# (spacing)  # Visual separator before class definition.
class Blockchain:  # Define chain manager for blocks and transactions.
    DIFFICULTY_THRESHOLD = 4 #    Number of leading zeros required(raise to make mining harder)  # PoW difficulty setting.
# (spacing)  # Visual separator between class members.
    def __init__(self):  # Initialize blockchain state.
        self.chain = [self._create_genesis_block()]  # Start chain with genesis block.
        self.pending_transactions = []  # Initialize mempool for queued transactions.
# (spacing)  # Visual separator before helper section.
    # Internal helpers  # Label for helper methods.
# (spacing)  # Visual separator before helper method.
    def _create_genesis_block(self):  # Create the first block in the chain.
            return Block(0, date.datetime.now(), [], 0)  # Return genesis block with no transactions and previous hash 0.
# (spacing)  # Visual separator between methods.
    @property  # Expose method as attribute-like property.
    def last_block(self):  # Return latest block in chain.
        return self.chain[-1]  # Access last element from chain list.
# (spacing)  # Visual separator before PoW section.
    # Proof of Work  # Label for mining-related methods.
# (spacing)  # Visual separator before PoW method.
    def proof_of_work(self, block):  # Mine by searching for nonce that satisfies difficulty target.
        """Increment nonce until the block hash starts with DIFFICULTY zeros."""  # Docstring describing PoW loop.
        target = "0" * self.DIFFICULTY_THRESHOLD  # Build target prefix string (e.g., "0000").
        while not block.hash.startswith(target):  # Continue until hash has required leading zeros.
            block.nonce += 1  # Try next nonce candidate.
            block.hash = block.hash_block()  # Recompute hash after nonce change.
        return block  # Return mined block that meets target.
# (spacing)  # Visual separator before transaction section.
    # Transactions  # Label for transaction helper methods.
# (spacing)  # Visual separator before add transaction method.
    def add_transaction(self, sender, recipient, amount):  # Queue a new transfer into pending pool.
        """Queue a transaction to be included in the next mined block."""  # Docstring for transaction enqueue behavior.
        tx = Transaction(sender, recipient, amount, timestamp=date.datetime.now())  # Create transaction with current time.
        self.pending_transactions.append(tx)  # Add new transaction to pending list.
        print(f"  [TX queued] {tx}")  # Print feedback that transaction was queued.
        return tx  # Return created transaction object.
# (spacing)  # Visual separator between methods.
    def get_balance(self, address):  # Compute net balance for a given address.
        """Walk the entire chain and tally credits/debits for an address."""  # Docstring describing full-chain scan.
        balance = 0  # Initialize running balance accumulator.
        for block in self.chain:  # Iterate through every block in blockchain.
            for tx in block.transactions:  # Iterate through every transaction in block.
                if tx.recipient == address:  # Check if address received this transaction.
                    balance += tx.amount  # Add incoming amount to balance.
                if tx.sender == address:  # Check if address sent this transaction.
                    balance -= tx.amount  # Subtract outgoing amount from balance.
        return balance  # Return final computed balance.
# (spacing)  # Visual separator before mining section.
# Mining  # Section label for mining workflow.
# (spacing)  # Visual separator before mining method.
    def mine_block(self, miner_address):  # Mine a new block from pending transactions.
        """  # Start docstring for mining workflow.
        Bundle pending transactions (plus a coinbase reward) into a new block,  # Explain included transactions.
        run Proof of Work, then append to the chain.  # Explain mining and append steps.
        """  # End docstring.
        # Coinbase reward to the miner  # Explain purpose of reward transaction.
        reward_tx = Transaction("NETWORK", miner_address, 50, timestamp=None)  # Create mining reward transaction.
        transactions = self.pending_transactions + [reward_tx]  # Combine queued transactions with reward.
# (spacing)  # Visual separator before block creation.
        new_block = Block(  # Instantiate next block candidate.
            index=self.last_block.index + 1,  # Set index to previous index plus one.
            timestamp=date.datetime.now(),  # Timestamp block with current time.
            transactions=transactions,  # Attach selected transactions.
            previous_hash=self.last_block.hash,  # Link to previous block's hash.
        )  # Finish constructing new block object.
# (spacing)  # Visual separator before mining prints.
        print(f"\nMining block #{new_block.index}…", end=" ", flush=True)  # Print mining start status on same line.
        new_block = self.proof_of_work(new_block)  # Run PoW to solve nonce/hash target.
        print(f"solved! (nonce={new_block.nonce})")  # Print successful mining result.
# (spacing)  # Visual separator before chain update.
        self.chain.append(new_block)  # Append mined block to blockchain.
        self.pending_transactions = []  # clear the pool  # Reset pending pool after block commit.
        return new_block  # Return newly mined block.
# (spacing)  # Visual separator before validation section.
# Chain Validation  # Section label for chain integrity checks.
# (spacing)  # Visual separator before validation method.
    def is_valid(self):  # Validate blockchain integrity and PoW constraints.
        """  # Start validation method docstring.
        Verify the entire chain:  # Explain that full chain is checked.
          1. Each block's stored hash matches a fresh recalculation.  # Integrity rule for block contents.
          2. Each block's previous_hash matches the actual hash of the prior block.  # Linkage rule between blocks.
          3. Every block's hash satisfies the Proof-of-Work difficulty.  # Difficulty rule for mined blocks.
        """  # End validation method docstring.
        target = "0" * self.DIFFICULTY_THRESHOLD  # Build required hash prefix.
        for i in range(1, len(self.chain)):  # Iterate over all non-genesis blocks.
            current = self.chain[i]  # Reference current block under validation.
            previous = self.chain[i - 1]  # Reference immediately previous block.
# (spacing)  # Visual separator before hash integrity check.
            # 1. Hash integrity  # Label first validation rule.
            if current.hash != current.hash_block():  # Recompute and compare current block hash.
                print(f"  ✗ Block #{i} hash is invalid.")  # Report hash mismatch failure.
                return False  # Stop validation and report invalid chain.
# (spacing)  # Visual separator before chain linkage check.
            # 2. Chain linkage  # Label second validation rule.
            if current.previous_hash != previous.hash:  # Verify parent hash pointer is correct.
                print(f"  ✗ Block #{i} is not linked to block #{i - 1}.")  # Report broken chain linkage.
                return False  # Stop validation and report invalid chain.
# (spacing)  # Visual separator before PoW check.
            # 3. Proof-of-Work  # Label third validation rule.
            if not current.hash.startswith(target):  # Verify hash satisfies difficulty prefix.
                print(f"  ✗ Block #{i} does not satisfy proof-of-work.")  # Report PoW failure.
                return False  # Stop validation and report invalid chain.
# (spacing)  # Visual separator before success return.
        return True  # All checks passed; chain is valid.
# (spacing)  # Visual separator before demo section.
# Demo  # Section label for script demonstration code.
# (spacing)  # Visual separator before executable script block.
if __name__ == "__main__":  # Run demo only when executed as script.
    blc = Blockchain()  # Create blockchain instance for demonstration.
# (spacing)  # Visual separator before intro print.
    print("=== Blockcoin — PoW + Validation + Transactions ===\n")  # Print demo title banner.
# (spacing)  # Visual separator before mining loop.
    # Mine 20 blocks  # Comment describing demo loop purpose.
    for i in range(20):  # Repeat mining workflow for 20 blocks.
        print(f"-- Queueing transactions for block {i+1} --")  # Show queueing status for each block.
        blc.add_transaction("Alice", "Bob", 10)  # Queue transfer from Alice to Bob.
        blc.add_transaction("Bob", "Charlie", 5)  # Queue transfer from Bob to Charlie.
        blc.mine_block(miner_address="Alice")  # Mine block and reward Alice.
# (spacing)  # Visual separator before balance output.
    # --- Balances ---  # Section label for balance reporting.
    print("\n=== Balances ===")  # Print balances heading.
    for name in ["Alice", "Bob", "Charlie", "Dave"]:  # Iterate over sample users.
        print(f"  {name}: {blc.get_balance(name)} BLC")  # Print each user's computed balance.
# (spacing)  # Visual separator before chain dump.
    # --- Chain dump ---  # Section label for chain printout.
    print("\n=== Blockchain ===")  # Print blockchain heading.
    for block in blc.chain:  # Iterate through all blocks in chain.
        print(block)  # Print formatted block details.
# (spacing)  # Visual separator before validation output.
    # --- Validation ---  # Section label for chain validation output.
    print("=== Chain Validation ===")  # Print validation heading.
    print("  Chain valid?", blc.is_valid())  # Print whether chain currently validates.
# (spacing)  # Visual separator before second chain dump.
    # --- Chain dump ---  # Section label for second chain printout.
    print("\n=== Blockchain ===")  # Print blockchain heading again.
    for block in blc.chain:  # Iterate through all blocks again.
        print(block)  # Print formatted block details again.
# (spacing)  # Visual separator before tamper test.
    # --- Tamper test ---  # Section label for integrity attack simulation.
    print("\n-- Tampering with block #1 --")  # Announce tampering test.
    blc.chain[1].transactions[0].amount = 9999  # mutate a transaction  # Corrupt a historical transaction amount.
    print("  Chain valid after tamper?", blc.is_valid())  # Re-run validation to demonstrate tamper detection.
