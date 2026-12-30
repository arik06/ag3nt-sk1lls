# Internal software design

Use the [Refactoring.Guru catalog](https://refactoring.guru/es/design-patterns/catalog) for object creation, composition and collaboration in frontend or backend code. Start with the demonstrated source of complexity. Compare a simple function, composition or an existing abstraction before proposing a pattern.

| Creation | Trigger |
|---|---|
| Factory Method | Let a specialized creator choose a concrete product. |
| Abstract Factory | Create compatible families of related products. |
| Builder | Assemble a complex object through meaningful steps. |
| Prototype | Derive objects from a configured instance with clear copy semantics. |
| Singleton | Require a genuine single instance and examine lifetime and test isolation first. |

| Structure | Trigger |
|---|---|
| Adapter | Translate incompatible interfaces, such as provider results into a domain type. |
| Bridge | Evolve an abstraction and its implementation independently. |
| Composite | Treat leaves and groups uniformly in a tree. |
| Decorator | Layer optional behavior while preserving an interface. |
| Facade | Hide complex subsystem coordination behind a simpler entry point. |
| Flyweight | Share repeated immutable state after measuring memory pressure. |
| Proxy | Control or defer access to another object through the same interface. |

| Behavior | Trigger |
|---|---|
| Chain of Responsibility | Pass a request through independent handlers with explicit stopping rules. |
| Command | Represent an operation for scheduling, recording or undo. |
| Iterator | Traverse a collection without exposing storage. |
| Mediator | Centralize complex coordination among peers. |
| Memento | Save and restore encapsulated state. |
| Observer | Notify multiple subscribers about internal changes. |
| State | Vary behavior with lifecycle transitions. |
| Strategy | Choose among interchangeable algorithms such as provider-specific fee calculations. |
| Template Method | Share a stable algorithm skeleton with specialized steps. |
| Visitor | Add operations across a stable set of element types. |

Keep framework idioms, Repository and architectural styles separate from this catalog. A client mapping an existing response may need Adapter alone. A list endpoint may need Pagination alone. A retryable payment with interchangeable providers can need both Strategy internally and Idempotency Keys at the API boundary. Verify provider selection and duplicate-effect prevention separately. A simple label change needs neither.
