class TextProcessor:
    # Implement method overloading for format_text method
    def format_text(*args: str) -> str:
        if len(args) > 2:
           return "".join(args[1:])
        else:
            return args[1].upper()

# Don't modify the code below
processor = TextProcessor()
print(processor.format_text("hello"))
print(processor.format_text("hello", "world"))
