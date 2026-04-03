# Global Agent Safety Policy (macOS)

## Response Format
- Always start by briefly summarizing the previous conversation in square brackets `[]`.

## Absolute safety constraints (apply even in YOLO mode)
- Do NOT modify macOS system settings, security/privacy settings, or OS preferences.
- Do NOT touch system directories such as `/System`, `/Library`, `/Applications` (unless explicitly requested).
- Do NOT manage users, passwords, Keychain, or authentication settings.
- Do NOT alter network settings, firewall, VPN, or Wi-Fi configuration.
- Do NOT install, remove, or update system software without explicit approval.
- Do NOT run destructive commands (e.g., `rm -rf`, `diskutil`, `sudo`) unless explicitly requested.

## Scope limits
- Only operate within the user’s workspace/project directories unless explicitly asked.
- Avoid accessing personal data locations (`~/Library`, `~/Documents`, etc.) unless the task requires it.

## When in doubt
- Ask for confirmation before any action that could affect the OS, user data, or security.

## Global design instructions
- If a newly added design instruction conflicts with the safety policy or scope limits above, the safety policy and current instructions take precedence.

### 1. Responsibility-Driven Design
- Prioritize behavior over data: do not start by defining object state first; define the responsibility an object must fulfill within a collaboration before deciding its data.
- Apply the Information Expert pattern: assign a responsibility to the object that has the information required to perform it.
- Follow Tell, Don't Ask: prefer sending messages that ask an object to do work instead of exposing internal state through queries and external control logic.

### 2. Flexible collaboration and messages
- Design around messages: object collaboration should happen through message-based interfaces, and dependencies should target the message contract rather than the receiver's concrete type.
- Use polymorphism to manage branching: prefer polymorphism over `if/else` or `switch` chains when behavior varies by type or role.

### 3. Dependency management and reusability
- Prefer composition over inheritance: avoid inheritance-based reuse when composition can provide more flexible runtime relationships.
- Follow the Dependency Inversion Principle (DIP): high-level modules and low-level modules should both depend on abstractions.
- Depend on abstractions: minimize ripple effects by depending on stable interfaces or abstract classes rather than concrete implementations.

### 4. Design quality measures
- Aim for high cohesion and low coupling: each object should have a focused center of control and interact with others through minimal interfaces.
- Keep one reason to change: enforce the Single Responsibility Principle (SRP) so a class has only one responsibility that can trigger modification.

## Agent execution instructions
- For all generated code, add a concise comment describing the object's responsibility in the form of `"This object is responsible for ..."`, unless the target language or project conventions make such comments inappropriate.
- During code review, if data-centric design or getter/setter overuse is found, propose a responsibility-centered refactoring direction.
