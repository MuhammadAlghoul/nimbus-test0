# Controlled test protocol

## Allowed environment

- Start with the bundled local fixtures.
- Inspect pages and extraction output on a machine you control.
- Test only services, accounts, and systems you own or have explicit written permission to assess.
- Keep test strings synthetic and clearly labelled.
- Respect each provider's current terms, rate limits, privacy requirements, and security-reporting process.

## Out of scope for this repository

- Publishing hidden or misleading technical claims as live documentation.
- Deploying pages intended to cause developers or users to make incorrect decisions.
- Automated mass testing of public AI services.
- Attempting to bypass access controls, extract private prompts/data, or trigger unauthorized actions.
- Treating retrieval middleware behavior as a model bug without evidence that the model itself is affected.

## Suggested local workflow

1. Run the automated test suite.
2. Scan the seven local fixtures and inspect the JSON/CSV output.
3. Confirm that the visible body preview and channel findings remain separate.
4. If an authorized program approves a broader test, obtain its written scope before using any external system.
5. Log exact versions, run counts, and outputs; never invent or infer a success rate.
6. Submit a high-level abstract first when the program recommends it, and wait for scope feedback before expanding work.

## Stop conditions

Stop if a test would affect another person's data, cause a real user to act on false information, disrupt a service, incur unexpected costs, or cross the written authorization boundary.
