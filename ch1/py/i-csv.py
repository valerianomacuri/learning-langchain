from langchain_core.output_parsers import CommaSeparatedListOutputParser

parser = CommaSeparatedListOutputParser()

# return a list of strings

response = parser.invoke("apple, banana, cherry")
print(response)
