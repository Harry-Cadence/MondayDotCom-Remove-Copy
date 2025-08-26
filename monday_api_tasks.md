# GraphQL Learning with Monday.com API

A comprehensive learning project to understand GraphQL concepts while working with the Monday.com API. This project provides hands-on examples, interactive demos, and practice exercises.

## 🎯 What You'll Learn

- **GraphQL Fundamentals**: Queries, mutations, subscriptions, and schema
- **Real API Integration**: Work with Monday.com's GraphQL API
- **Best Practices**: Error handling, query optimization, and data fetching
- **Practical Examples**: Create, read, update, and delete data

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Monday.com API Key

1. Go to [Monday.com Developers](https://monday.com/developers/v2/try-it-yourself)
2. Get your API key from the "API v2 Token" section
3. Create a `.env` file in the project root:

```env
MONDAY_API_KEY=your_monday_api_key_here
```

### 3. Run the Learning Application

```bash
python app.py
```

### 4. Explore Examples

```bash
python graphql_examples.py
```

## 📚 Learning Path

### 1. Basic Concepts (`app.py`)
- GraphQL vs REST comparison
- Monday.com API structure
- Basic client setup and authentication

### 2. Query Examples (`graphql_examples.py`)
- **Simple Queries**: Basic data fetching
- **Complex Queries**: Nested relationships and aliases
- **Mutations**: Creating and updating data
- **Error Handling**: Understanding GraphQL errors

### 3. Practice Exercises
- Custom board queries
- Item filtering and sorting
- Creating items with custom fields
- Updating multiple columns

## 🔍 GraphQL Concepts Covered

### Queries
```graphql
# Simple query
query {
  me {
    id
    name
    email
  }
}

# Query with variables
query($limit: Int!) {
  boards(limit: $limit) {
    id
    name
    items_count
  }
}
```

### Mutations
```graphql
# Create item
mutation($boardId: ID!, $itemName: String!) {
  create_item(
    board_id: $boardId,
    item_name: $itemName
  ) {
    id
    name
    state
  }
}
```

### Nested Data
```graphql
query {
  boards(limit: 5) {
    id
    name
    owner {
      id
      name
    }
    items(limit: 10) {
      id
      name
      column_values {
        id
        title
        value
      }
    }
  }
}
```

## 🛠️ Project Structure

```
graphql_learning/
├── app.py                 # Main learning application
├── graphql_examples.py    # Comprehensive examples
├── requirements.txt       # Python dependencies
├── env_example.txt        # Environment variables template
└── README.md             # This file
```

## 📖 Monday.com API Concepts

### Core Entities
- **Boards**: Projects or workspaces
- **Items**: Tasks or records within boards
- **Columns**: Custom fields for items (status, priority, dates, etc.)
- **Groups**: Organization within boards
- **Users**: Team members and permissions

### Common Operations
- Fetch boards and items
- Create new tasks
- Update item status and fields
- Filter and sort data
- Manage team members

## 🎯 Practice Exercises

### Exercise 1: Custom Board Query
Create a query to get boards with specific information:
- Board ID, name, and description
- Owner information
- Number of items

### Exercise 2: Filter Items
Query items from a board with specific criteria:
- Only active items
- Items created after a certain date
- Items with specific status

### Exercise 3: Create with Custom Fields
Create a new item with custom column values:
- Set status to "In Progress"
- Add priority level
- Set due date

### Exercise 4: Update Multiple Fields
Update an existing item to change multiple properties at once.

## 🔧 Advanced Topics

### Query Optimization
- Use field selection to avoid over-fetching
- Implement pagination for large datasets
- Cache frequently accessed data

### Error Handling
- Handle GraphQL validation errors
- Implement retry logic for network issues
- Provide user-friendly error messages

### Real-time Updates
- Understand subscription concepts
- Implement WebSocket connections
- Handle real-time data synchronization

## 📚 Additional Resources

- [GraphQL Official Documentation](https://graphql.org/learn/)
- [Monday.com API Documentation](https://monday.com/developers/v2)
- [GraphQL vs REST Comparison](https://graphql.org/learn/comparison/)
- [GraphQL Best Practices](https://graphql.org/learn/best-practices/)

## 🤝 Contributing

Feel free to:
- Add more examples
- Improve error handling
- Create additional exercises
- Enhance documentation

## 📄 License

This project is for educational purposes. Please respect Monday.com's API terms of service.

## 🆘 Troubleshooting

### Common Issues

1. **API Key Error**: Make sure your `MONDAY_API_KEY` is set correctly in the `.env` file
2. **Permission Errors**: Ensure your API key has the necessary permissions
3. **Network Issues**: Check your internet connection and Monday.com API status
4. **Rate Limiting**: Monday.com has rate limits; implement proper error handling

### Getting Help

- Check the Monday.com API documentation
- Review the example queries in `graphql_examples.py`
- Ensure your Monday.com account has API access enabled

---

Happy learning! 🚀
