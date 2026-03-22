MCQ_TYPES = [
    {"id": 1, "name": "JavaScript / React.js"},
    {"id": 2, "name": "Python / Django / FastAPI"},
    {"id": 3, "name": "API / HTTP"},
    {"id": 4, "name": "Network / SQL"},
    {"id": 5, "name": "HTML / CSS"},
    {"id": 6, "name": "General tech knowledge"}
]

QUESTIONS = {
    1: [
        {
            "id": 1,
            "question": "What is the JavaScript method used to declare an integer-type variable?",
            "options": ["var, let", "const", "int", "public int"],
            "correct_answer": "var, let"
        },
        {
            "id": 2,
            "question": "How do you define an arrow function in JavaScript?",
            "options": [
                "(parameters) => { instructions }",
                "function(parameters) { instructions }",
                "=> (parameters) { instructions }"
            ],
            "correct_answer": "(parameters) => { instructions }"
        },
        {
            "id": 3,
            "question": "Which JavaScript library is used for global state management in React?",
            "options": ["Redux", "Axios", "jQuery", "Lodash"],
            "correct_answer": "Redux"
        },
        {
            "id": 4,
            "question": "In React, which lifecycle method is called after the initial render of the component?",
            "options": [
                "componentDidMount()",
                "componentWillUnmount()",
                "componentDidUpdate()",
                "useEffect({}, [mount])",
                "constructor()"
            ],
            "correct_answer": "componentDidMount()"
        },
        {
            "id": 5,
            "question": "What is the difference between a class component and a functional component in React?",
            "options": [
                "Class components have local state, whereas functional components do not have state.",
                "Class components are faster, functional components are deprecated.",
                "Class components are used only for testing."
            ],
            "correct_answer": "Class components have local state, whereas functional components do not have state."
        },
        {
            "id": 21,
            "question": "What is the difference between 'let' and 'var' in JavaScript for declaring variables?",
            "options": [
                "No difference, they are interchangeable",
                "'let' is used to declare local variables, whereas 'var' declares global variables",
                "'var' is used to declare local variables, whereas 'let' declares global variables"
            ],
            "correct_answer": "'let' is used to declare local variables, whereas 'var' declares global variables"
        },
        {
            "id": 22,
            "question": "How do you include a comment in your JavaScript code?",
            "options": [
                "// This is a comment",
                "/* This is a comment */",
                "# This is a comment",
                "<!-- This is a comment -->"
            ],
            "correct_answer": "// This is a comment"
        },
        {
            "id": 23,
            "question": "Which JavaScript method is used to add an element to the end of an array?",
            "options": ["push()", "append()", "add()", "extend()"],
            "correct_answer": "push()"
        },
        {
            "id": 37,
            "question": "What is the main purpose of React Server Components (RSC) introduced in React 19?",
            "options": [
                "Server-side rendering with zero client bundle impact",
                "Client-side state management",
                "Static site generation only",
                "CSS-in-JS optimization"
            ],
            "correct_answer": "Server-side rendering with zero client bundle impact"
        },
        {
            "id": 40,
            "question": "Which React hook was stabilized in React 19 for handling promises directly?",
            "options": [
                "use() hook",
                "useTransition()",
                "useDeferredValue()",
                "useOptimistic()"
            ],
            "correct_answer": "use() hook"
        },
        {
            "id": 41,
            "question": "What does 'TypeScript 5.6' introduce for better inference in 2026?",
            "options": [
                "Improved const type parameters",
                "Pattern matching",
                "Union type narrowing",
                "Effect system"
            ],
            "correct_answer": "Improved const type parameters"
        }
    ],
    2: [
        {
            "id": 6,
            "question": "What is the latest stable version of Python?",
            "options": ["Python 3.9", "Python 2.7", "Python 4.0", "Python 3.16"],
            "correct_answer": "Python 3.16"
        },
        {
            "id": 7,
            "question": "Which Python framework is commonly used for web development?",
            "options": ["Spring", "Flask", "Ruby on Rails", "Express"],
            "correct_answer": "Flask"
        },
        {
            "id": 8,
            "question": "How do you define a route in FastAPI for a RESTful API?",
            "options": [
                "With the decorator @app.route('/')",
                "With @app.get()",
                "With @app.post()",
                "With @route('/')"
            ],
            "correct_answer": "With @app.get()"
        },
        {
            "id": 9,
            "question": "What is the role of the model layer in Django’s MVC architecture?",
            "options": [
                "Handle data and business logic",
                "Control routes",
                "Handle the user interface",
                "Handle static files"
            ],
            "correct_answer": "Handle data and business logic"
        },
        {
            "id": 10,
            "question": "What is the fundamental difference between Django and FastAPI?",
            "options": [
                "Django is a full-stack framework, whereas FastAPI is a framework for RESTful APIs.",
                "Django is faster than FastAPI",
                "FastAPI is a CMS",
                "Django is mainly used for automation"
            ],
            "correct_answer": "Django is a full-stack framework, whereas FastAPI is a framework for RESTful APIs."
        },
        {
            "id": 26,
            "question": "What is the main difference between Django and FastAPI regarding route management?",
            "options": [
                "Django uses class-based views to handle routes, whereas FastAPI uses asynchronous functions for endpoints.",
                "Django uses asynchronous functions to handle routes, whereas FastAPI uses class-based views.",
                "Both frameworks use the same approach for route management.",
                "Django does not support route management."
            ],
            "correct_answer": "Django uses class-based views to handle routes, whereas FastAPI uses asynchronous functions for endpoints."
        },
        {
            "id": 27,
            "question": "What is the main function of the ORM (Object-Relational Mapping) in Django?",
            "options": [
                "The ORM maps Python objects to relational database tables.",
                "The ORM is used to create user interfaces in Django.",
                "The ORM handles routes in Django.",
                "The ORM is responsible for managing static files."
            ],
            "correct_answer": "The ORM maps Python objects to relational database tables."
        },
        {
            "id": 28,
            "question": "How do you define a data model in Django?",
            "options": [
                "By creating a Python class inheriting from models.Model and defining the database fields as attributes of this class.",
                "By using JSON files to define the database structure.",
                "By writing a SQL query to create the corresponding database table.",
                "By using YAML files to define the database structure."
            ],
            "correct_answer": "By creating a Python class inheriting from models.Model and defining the database fields as attributes of this class."
        },
        {
            "id": 29,
            "question": "Which Python library is used to create RESTful APIs with FastAPI?",
            "options": [
                "Flask",
                "Django",
                "Tornado",
                "FastAPI does not require an external library to create RESTful APIs."
            ],
            "correct_answer": "FastAPI does not require an external library to create RESTful APIs."
        },
        {
            "id": 30,
            "question": "What is FastAPI’s main feature compared to other Python frameworks for building APIs?",
            "options": [
                "FastAPI supports automatic generation of interactive documentation (Swagger) for APIs.",
                "FastAPI is slower than other Python frameworks.",
                "FastAPI is not suitable for building RESTful APIs.",
                "FastAPI only supports GraphQL APIs."
            ],
            "correct_answer": "FastAPI supports automatic generation of interactive documentation (Swagger) for APIs."
        },
        {
            "id": 31,
            "question": "What is the difference between a list and a tuple in Python?",
            "options": [
                "A list is mutable (modifiable), whereas a tuple is immutable (not modifiable).",
                "A list is sorted by default, whereas a tuple is not sorted.",
                "A list can contain data of different types, whereas a tuple can only contain data of the same type.",
                "Lists and tuples are interchangeable in Python."
            ],
            "correct_answer": "A list is mutable (modifiable), whereas a tuple is immutable (not modifiable)."
        },
        {
            "id": 32,
            "question": "What is a 'lambda' function in Python and how is it used?",
            "options": [
                "A lambda function is an anonymous function used to create simple functions in a single line of code.",
                "A lambda function is used to handle exceptions in Python.",
                "A lambda function is used to create loops in Python.",
                "A lambda function is an internal Python function used to sort lists."
            ],
            "correct_answer": "A lambda function is an anonymous function used to create simple functions in a single line of code."
        },
        {
            "id": 33,
            "question": "What is the advantage of using the 'with' statement in Python?",
            "options": [
                "The 'with' statement automatically handles closing resources such as files after their use.",
                "The 'with' statement is used to create loops in Python.",
                "The 'with' statement is used to create anonymous functions in Python.",
                "The 'with' statement is used to handle exceptions in Python."
            ],
            "correct_answer": "The 'with' statement automatically handles closing resources such as files after their use."
        },
        {
            "id": 34,
            "question": "How can you swap the values of two variables in Python without using a temporary variable?",
            "options": [
                "a, b = b, a",
                "a = b, b = a",
                "a = b",
                "a = a + b, b = a - b, a = a - b"
            ],
            "correct_answer": "a, b = b, a"
        },
        {
            "id": 35,
            "question": "What is the main difference between a class and an instance in Python?",
            "options": [
                "A class is a collection of instances, whereas an instance is a specific representation of a class.",
                "A class is a function in Python, whereas an instance is a variable.",
                "A class is immutable, whereas an instance is mutable.",
                "A class and an instance are interchangeable in Python."
            ],
            "correct_answer": "A class is a collection of instances, whereas an instance is a specific representation of a class."
        },
        {
            "id": 38,
            "question": "Which Python feature was added in 3.12 for better performance called 'Faster CPython'?",
            "options": [
                "Adaptive interpreter optimizations",
                "New garbage collector",
                "JIT compiler",
                "Async/await improvements"
            ],
            "correct_answer": "Adaptive interpreter optimizations"
        },
        {
            "id": 39,
            "question": "What is the primary benefit of FastAPI's Pydantic V2 released in 2024?",
            "options": [
                "10x faster validation and better error messages",
                "Database ORM integration",
                "Frontend template engine",
                "Authentication middleware"
            ],
            "correct_answer": "10x faster validation and better error messages"
        }
    ],
    3: [
        {
            "id": 11,
            "question": "Which HTTP method is used to retrieve data from a server without modifying it?",
            "options": ["GET", "POST", "PUT", "DELETE"],
            "correct_answer": "GET"
        },
        {
            "id": 12,
            "question": "What does the acronym 'URL' stand for?",
            "options": [
                "Uniform Resource Locator",
                "Universal Reference Language",
                "User Resource Library",
                "Unified Request Line"
            ],
            "correct_answer": "Uniform Resource Locator"
        },
        {
            "id": 25,
            "question": "What does the acronym 'API' stand for in computing?",
            "options": [
                "Application Programming Interface",
                "Advanced Programming Interface",
                "Automated Program Integration",
                "Application Program Interface"
            ],
            "correct_answer": "Application Programming Interface"
        }
    ],
    4: [
        {
            "id": 13,
            "question": "What does the acronym 'SQL' stand for in databases?",
            "options": [
                "Structured Query Language",
                "Simple Query Language",
                "System Query Language",
                "Structured Question Language"
            ],
            "correct_answer": "Structured Query Language"
        },
        {
            "id": 14,
            "question": "What is the main difference between SQL and NoSQL?",
            "options": [
                "SQL is based on relational tables, whereas NoSQL is based on documents, graphs or other data structures.",
                "SQL is faster than NoSQL.",
                "NoSQL does not support transactions.",
                "SQL is more suitable for mobile applications."
            ],
            "correct_answer": "SQL is based on relational tables, whereas NoSQL is based on documents, graphs or other data structures."
        }
    ],
    5: [
        {
            "id": 15,
            "question": "Which HTML tag is used to create an unordered list?",
            "options": ["<ul>", "<ol>", "<li>", "<p>"],
            "correct_answer": "<ul>"
        },
        {
            "id": 16,
            "question": "Which CSS property is used to set the text color?",
            "options": ["background-color", "text-color", "color", "font-color"],
            "correct_answer": "color"
        },
        {
            "id": 24,
            "question": "How do you include an image in an HTML page?",
            "options": [
                "<img src='image.jpg' alt='Image description'>",
                "<image href='image.jpg' alt='Image description'>",
                "<picture src='image.jpg' alt='Image description'>",
                "<img alt='Image description'>"
            ],
            "correct_answer": "<img src='image.jpg' alt='Image description'>"
        }
    ],
    6: [
        {
            "id": 17,
            "question": "What does the acronym 'HTTP' stand for in computing?",
            "options": [
                "Hypertext Transfer Protocol",
                "Hyperlink Text Transmission Protocol",
                "High-Tech Transfer Protocol",
                "Hypertext Text Transfer Protocol"
            ],
            "correct_answer": "Hypertext Transfer Protocol"
        },
        {
            "id": 18,
            "question": "Who is the inventor of Python?",
            "options": ["Guido van Rossum", "Elon Musk", "Mark Zuckerberg", "Tim Berners-Lee"],
            "correct_answer": "Guido van Rossum"
        },
        {
            "id": 19,
            "question": "What does 'JaneQ' mean?",
            "options": ["Jane Birkin", "Generated Questions", "A generic username", "Jane's Query"],
            "correct_answer": "Jane's Query"
        },
        {
            "id": 20,
            "question": "What is 'cloud computing'?",
            "options": [
                "Simulating clouds in video games",
                "Storing data on remote servers accessible via the Internet",
                "Analyzing weather data",
                "A type of space flight"
            ],
            "correct_answer": "Storing data on remote servers accessible via the Internet"
        },
        {
            "id": 36,
            "question": "Who is often credited with inventing the personal computer (PC)?",
            "options": ["Bill Gates", "Steve Jobs", "Alan Turing", "Charles Babbage"],
            "correct_answer": "Charles Babbage"
        }
    ]
}