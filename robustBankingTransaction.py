from pathlib import Path


# ============================================================
# CUSTOM EXCEPTIONS
# ============================================================

class InvalidAmountError(Exception):
    """Raised when an amount is zero, negative, or invalid."""
    pass


class InsufficientFundsError(Exception):
    """Raised when an account does not have enough money."""
    pass


class TransactionFileError(Exception):
    """Raised when transaction records cannot be stored."""
    pass


# ============================================================
# BANK ACCOUNT CLASS
# ============================================================

class Account:
    def __init__(self, account_number: str, owner: str):
        self.account_number = account_number
        self.owner = owner
        self.balance = 0.0

    def deposit(self, amount: float) -> None:
        """
        Deposit money into the account.
        """

        if amount <= 0:
            raise InvalidAmountError(
                "Deposit amount must be greater than zero."
            )

        self.balance += amount

    def withdraw(self, amount: float) -> None:
        """
        Withdraw money from the account.
        """

        if amount <= 0:
            raise InvalidAmountError(
                "Withdrawal amount must be greater than zero."
            )

        if amount > self.balance:
            raise InsufficientFundsError(
                "Insufficient funds for this withdrawal."
            )

        self.balance -= amount

    def __str__(self) -> str:
        return (
            f"Account: {self.account_number}, "
            f"Owner: {self.owner}, "
            f"Balance: ${self.balance:.2f}"
        )


# ============================================================
# BANKING TRANSACTION SIMULATOR
# ============================================================

class BankingSimulator:

    def __init__(
        self,
        account: Account,
        transaction_file: Path
    ):
        self.account = account
        self.transaction_file = transaction_file

    # --------------------------------------------------------
    # Store transaction in file
    # --------------------------------------------------------

    def record_transaction(
        self,
        transaction_type: str,
        amount: float
    ) -> None:

        record = (
            f"{transaction_type}: "
            f"${amount:.2f}, "
            f"Balance: ${self.account.balance:.2f}\n"
        )

        try:
            with self.transaction_file.open(
                "a",
                encoding="utf-8"
            ) as file:
                file.write(record)

        except (OSError, IOError) as error:
            raise TransactionFileError(
                "Unable to save transaction record."
            ) from error

    # --------------------------------------------------------
    # Deposit
    # --------------------------------------------------------

    def deposit(self, amount: float) -> None:

        self.account.deposit(amount)

        try:
            self.record_transaction(
                "DEPOSIT",
                amount
            )

        except TransactionFileError:
            # The account operation succeeded, but recording
            # the transaction failed.
            raise

    # --------------------------------------------------------
    # Withdraw
    # --------------------------------------------------------

    def withdraw(self, amount: float) -> None:

        self.account.withdraw(amount)

        try:
            self.record_transaction(
                "WITHDRAW",
                amount
            )

        except TransactionFileError:
            raise

    # --------------------------------------------------------
    # Display balance
    # --------------------------------------------------------

    def show_balance(self) -> None:
        print("\n" + str(self.account))


# ============================================================
# NUMERIC INPUT VALIDATION
# ============================================================

def get_numeric_amount() -> float:
    """
    Ask the user for a numeric amount.
    Invalid input is handled without crashing.
    """

    while True:

        user_input = input(
            "Enter amount: "
        ).strip()

        try:
            amount = float(user_input)

        except ValueError:
            print(
                "Invalid input. Please enter a numeric value."
            )
            continue

        else:
            return amount


# ============================================================
# MENU
# ============================================================

def show_menu() -> None:

    print("\n========== BANKING MENU ==========")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")


# ============================================================
# MAIN PROGRAM
# ============================================================

def run_banking_simulator() -> None:

    account = Account(
        account_number="ACC1001",
        owner="Ali Ahmad"
    )

    transaction_file = Path(
        "transactions.txt"
    )

    simulator = BankingSimulator(
        account,
        transaction_file
    )

    print("================================")
    print(" ROBUST BANKING SIMULATOR")
    print("================================")

    while True:

        show_menu()

        choice = input(
            "Choose an option (1-4): "
        ).strip()

        try:

            if choice == "1":

                amount = get_numeric_amount()

                simulator.deposit(amount)

            elif choice == "2":

                amount = get_numeric_amount()

                simulator.withdraw(amount)

            elif choice == "3":

                simulator.show_balance()

            elif choice == "4":

                print("Thank you for using the simulator.")
                break

            else:
                # Unsupported menu option
                raise ValueError(
                    "Unsupported menu option."
                )

        except InvalidAmountError as error:

            print(f"Amount error: {error}")

        except InsufficientFundsError as error:

            print(f"Transaction failed: {error}")

        except TransactionFileError as error:

            print(f"File error: {error}")

        except ValueError as error:

            print(f"Input error: {error}")

        else:
            print("Operation completed successfully.")

        finally:
            print(
                "Transaction attempt completed."
            )


# ============================================================
# AUTOMATED TEST SCENARIOS
# ============================================================

def run_tests() -> None:

    print("\n================================")
    print(" TEST SCENARIOS")
    print("================================")

    test_file = Path(
        "test_transactions.txt"
    )

    account = Account(
        account_number="TEST001",
        owner="Test User"
    )

    simulator = BankingSimulator(
        account,
        test_file
    )

    # --------------------------------------------------------
    # Test 1: Successful deposit
    # --------------------------------------------------------

    print("\nTEST 1: Successful deposit")

    try:
        simulator.deposit(500)

    except (
        InvalidAmountError,
        InsufficientFundsError,
        TransactionFileError
    ) as error:
        print("FAILED:", error)

    else:
        print(
            "PASSED: Deposited $500 successfully."
        )

    finally:
        print("Test 1 completed.")

    # --------------------------------------------------------
    # Test 2: Successful withdrawal
    # --------------------------------------------------------

    print("\nTEST 2: Successful withdrawal")

    try:
        simulator.withdraw(200)

    except (
        InvalidAmountError,
        InsufficientFundsError,
        TransactionFileError
    ) as error:
        print("FAILED:", error)

    else:
        print(
            "PASSED: Withdrew $200 successfully."
        )

    finally:
        print("Test 2 completed.")

    # --------------------------------------------------------
    # Test 3: Negative deposit
    # --------------------------------------------------------

    print("\nTEST 3: Negative deposit")

    try:
        simulator.deposit(-100)

    except InvalidAmountError as error:
        print(
            "PASSED:",
            error
        )

    else:
        print(
            "FAILED: Negative deposit was accepted."
        )

    finally:
        print("Test 3 completed.")

    # --------------------------------------------------------
    # Test 4: Zero withdrawal
    # --------------------------------------------------------

    print("\nTEST 4: Zero withdrawal")

    try:
        simulator.withdraw(0)

    except InvalidAmountError as error:
        print(
            "PASSED:",
            error
        )

    else:
        print(
            "FAILED: Zero withdrawal was accepted."
        )

    finally:
        print("Test 4 completed.")

    # --------------------------------------------------------
    # Test 5: Insufficient funds
    # --------------------------------------------------------

    print("\nTEST 5: Insufficient funds")

    try:
        simulator.withdraw(1000)

    except InsufficientFundsError as error:
        print(
            "PASSED:",
            error
        )

    else:
        print(
            "FAILED: Withdrawal was accepted."
        )

    finally:
        print("Test 5 completed.")

    # --------------------------------------------------------
    # Test 6: Numeric input validation
    # --------------------------------------------------------

    print("\nTEST 6: Invalid numeric input")

    invalid_input = "abc"

    try:
        float(invalid_input)

    except ValueError as error:
        print(
            "PASSED: Non-numeric input rejected."
        )

    else:
        print(
            "FAILED: Non-numeric input accepted."
        )

    finally:
        print("Test 6 completed.")

    # --------------------------------------------------------
    # Final test balance
    # --------------------------------------------------------

    print(
        "\nFinal test account balance:",
        f"${account.balance:.2f}"
    )


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    # Run automated tests first
    run_tests()

    # Start interactive simulator
    run_banking_simulator()
