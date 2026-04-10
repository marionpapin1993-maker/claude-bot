"""
Agent de code — propulsé par Claude Opus 4.6
Capacités : lecture/écriture de fichiers, exécution bash, analyse et génération de code
"""

import anyio
import sys
from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage, AssistantMessage, TextBlock

SYSTEM_PROMPT = """Tu es un agent de développement expert. Tu peux :
- Lire et analyser du code existant
- Écrire et modifier des fichiers
- Exécuter des commandes bash pour tester et compiler
- Expliquer, refactoriser, débugger et générer du code

Sois précis, concis et fournis toujours des exemples concrets."""

TOOLS = ["Read", "Write", "Edit", "Bash", "Glob", "Grep"]


async def run_agent(prompt: str, cwd: str = ".") -> None:
    print(f"\n[Agent] Traitement de votre demande...\n{'─' * 50}")

    async for message in query(
        prompt=prompt,
        options=ClaudeAgentOptions(
            model="claude-opus-4-6",
            cwd=cwd,
            allowed_tools=TOOLS,
            permission_mode="acceptEdits",
            system_prompt=SYSTEM_PROMPT,
            max_turns=30,
        ),
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock) and block.text.strip():
                    print(block.text)
        elif isinstance(message, ResultMessage):
            print(f"\n{'─' * 50}")
            if message.stop_reason != "end_turn":
                print(f"[Arrêt : {message.stop_reason}]")


def main() -> None:
    if len(sys.argv) > 1:
        prompt = " ".join(sys.argv[1:])
        anyio.run(run_agent, prompt)
    else:
        print("╔══════════════════════════════════╗")
        print("║        Agent de Code — Claude    ║")
        print("╚══════════════════════════════════╝")
        print("Tapez votre demande (ou 'quit' pour quitter)\n")

        while True:
            try:
                prompt = input("Vous : ").strip()
            except (KeyboardInterrupt, EOFError):
                print("\nAu revoir !")
                break

            if not prompt:
                continue
            if prompt.lower() in ("quit", "exit", "q"):
                print("Au revoir !")
                break

            anyio.run(run_agent, prompt)


if __name__ == "__main__":
    main()
