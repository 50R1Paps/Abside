### **Name**

Singleton Pattern

### **Synonyms**

Single Instance Pattern

### **Short Description**

Ensures a class has only one instance and provides a global point of access to it.

### **Author and Historical Notes**

Historical context and original authors: Erich Gamma, Richard Helm, Ralph Johnson, and John Vlissides

### **Related Design Patterns**

* Factory Method
* Prototype

### **Use Cases and When to Use It**

* Logging
* Configuration Management
* Database Connections

### **Pros**

* Ensures a single instance
* Provides global access
* Improves performance

### **Cons**

* Can be difficult to test
* Can make code harder to understand

### **Low-Level Detailed Description**

The Singleton pattern restricts a class from instantiating multiple objects. It creates a single instance of a class and provides a global point of access to it. This pattern is useful when a single instance of a class is required, such as in logging or configuration management.

### **Usage Example**

#### **Java Example**

```java
public class Singleton {
    private static Singleton instance;
    private Singleton() {}
    public static Singleton getInstance() {
        if (instance == null) {
            instance = new Singleton();
        }
        return instance;
    }
}
```

#### **Python Example**

```python
class Singleton:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Singleton, cls).__new__(cls)
        return cls._instance
```
