import asyncio
from fastmcp import Client

client = Client("http://127.0.0.1:8000/mcp")


async def main() -> None:

    async with client:

        # Discover available tools
        print("\n--- Available Tools ---")

        tools = await client.list_tools()

        for tool in tools:
            print(f"Name: {tool.name}")
            print(f"Description: {tool.description}")
            print(f"Schema: {tool.inputSchema}")
            print()

        # Tool 1: List employees
        print("\n--- All Employees ---")

        result = await client.call_tool(
            "list_employees", {}
        )
        print(result.data)

        # Tool 2: Get employee by ID
        print("\n--- Employee by ID ---")

        result = await client.call_tool(
            "get_employee",
            {"employee_id": 101}
        )
        print(result.data)

        # Tool 3: Get employees by department
        print("\n--- Employees by Department ---")

        result = await client.call_tool(
            "get_employees_by_department",
            {"department": "Finance"}
        )
        print(result.data)

        # Tool 4: List departments
        print("\n--- All Departments ---")

        result = await client.call_tool(
            "list_departments", {}
        )
        print(result.data)

        # Test invalid employee ID
        print("\n--- Invalid Employee ID ---")

        result = await client.call_tool(
            "get_employee",
            {"employee_id": -1}
        )
        print(result.data)

        # Test nonexistent employee
        print("\n--- Nonexistent Employee ---")

        result = await client.call_tool(
            "get_employee",
            {"employee_id": 999}
        )
        print(result.data)

        # Test nonexistent department
        print("\n--- Nonexistent Department ---")

        result = await client.call_tool(
            "get_employees_by_department",
            {"department": "Unknown"}
        )
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())