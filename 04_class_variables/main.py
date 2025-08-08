class Bank:
    bank_name = "ABC bank"

    @classmethod
    def change_bank_name(cls, name):
        cls.bank_name = name

if __name__ == "__main__":
    user1 = Bank()
    user2 = Bank()

    print("Before changing bank name:")
    print(f"User1 bank name {user1.bank_name}")
    print(f"User2 bank name {user1.bank_name}")

    Bank.change_bank_name("XYZ bank")

    print("\nAfter changiing bank name:")
    print(f"User1 bank name {user1.bank_name}")
    print(f"User2 bank name {user1.bank_name}")