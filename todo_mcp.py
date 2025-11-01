##import libraries

from fastmcp import FastMCP
from typing import Annotated,NamedTuple
from todo_db import TodoDB


#create 
todo_db = TodoDB()
#todo_db.sample_data()

class TOdO(NamedTuple):
    filename: Annotated[str, "source file containing #TODO"]
    text: Annotated[str, "look for text #TODO"]
    line_num: Annotated[int, "line number of #TODO"]

#create MCP server

mcp= FastMCP('TODO-MCP')


# tools
@mcp.tool()
def add_tods(todos: list[TOdO])-> int:
    for todo in todos:
        todo_db.add(todo[0], todo[1], todo[2])
    return len(todos)

@mcp.tool(   
        name="tool_add_todo",
        description=" Add a single #TODO to a file"
)

def add_todo(
        filename: Annotated[str, "source file containing #TODO"],
        text: Annotated[str, "look for text #TODO"],
        line_num: Annotated[int, "line number of #TODO"]
):
    return todo_db.add(filename, text, line_num)

#Resource
@mcp.resource(
        name ="resource_gets_todos_for_file",
        description="Get all todo from a file returns an empty array if source files doesnt exist or there are no #TODO from the file",
        uri="todo://{filename}/todos"
)
def get_todos_for_file(
        filename: Annotated[str, "source file containing #TODO"]
)-> list[str]:  
    todo = todo_db.get(filename)

    return [text for text in todo.values()]


#start the mcp
def main():
    mcp.run()

if __name__ == "__main__":
    main()
