from hack_funcs import H_Recon

class Main(H_Recon):
    def __init__(self):
        super().__init__()  # Calls H_Recon's __init__ (if defined)

    def main(self):
        print("Available functions in H_Recon:")
        functions = [func for func in dir(self) if callable(getattr(self, func)) and not func.startswith("__")]
        for idx, func in enumerate(functions, 1):
            print(f"{idx}. {func}")

        choice = input("Enter the number of the function to call: ")
        try:
            idx = int(choice) - 1
            func_name = functions[idx]
            func = getattr(self, func_name)
            # For demonstration, we assume functions take no arguments
            result = func()
            print(f"Result of {func_name}: {result}")
        except (IndexError, ValueError):
            print("Invalid choice.")
        except Exception as e:
            print(f"Error calling function: {e}")


if __name__ == "__main__":
    M = Main()
    M.main()