import tkinter as tk
from tkinter import ttk


class PDA:
    def __init__(self):
        self.initial_state = "q0"
        self.final_states = ["q2"]
        self.initial_stack = "Z"

        self.transitions = [
            ("q0", "a", "Z", "q0", "AZ"),
            ("q0", "a", "A", "q0", "AA"),

            ("q0", "b", "A", "q1", "e"),
            ("q1", "b", "A", "q1", "e"),

            ("q1", "e", "Z", "q2", "Z")
        ]

    def simulate(self, string):

        log = []

        stack = [self.initial_stack]
        state = self.initial_state

        log.append((state, "-", str(stack)))

        for symbol in string:

            top = stack[-1]
            found = False

            for q, inp, stk, nq, push in self.transitions:

                if state == q and symbol == inp and top == stk:

                    state = nq

                    stack.pop()

                    if push != "e":
                        for c in reversed(push):
                            stack.append(c)

                    found = True
                    break

            log.append((state, symbol, str(stack)))

            if not found:
                return log, "REJECTED"

        changed = True

        while changed:

            changed = False

            if len(stack) == 0:
                break

            top = stack[-1]

            for q, inp, stk, nq, push in self.transitions:

                if state == q and inp == "e" and top == stk:

                    state = nq

                    stack.pop()

                    if push != "e":
                        for c in reversed(push):
                            stack.append(c)

                    changed = True
                    break

        result = "ACCEPTED" if state in self.final_states else "REJECTED"

        log.append(("Final State", state, ""))
        log.append(("Final Stack", str(stack), ""))

        return log, result


class PDAApp:
    def __init__(self, root):

        self.root = root
        self.root.title("PDA Simulator")
        self.root.geometry("850x500")

        self.pda = PDA()

        title = tk.Label(
            root,
            text="PDA Simulator\nBahasa: aⁿbⁿ",
            font=("Arial", 16, "bold")
        )
        title.pack(pady=10)

        frame = tk.Frame(root)
        frame.pack()

        tk.Label(frame, text="Input String:").pack(side=tk.LEFT)

        self.entry = tk.Entry(frame, width=30, font=("Arial", 12))
        self.entry.pack(side=tk.LEFT, padx=10)

        tk.Button(
            frame,
            text="Simulate",
            command=self.run_simulation
        ).pack(side=tk.LEFT)

        columns = ("State", "Input", "Stack")

        self.tree = ttk.Treeview(
            root,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=250)

        self.tree.pack(pady=15)

        self.result_label = tk.Label(
            root,
            text="",
            font=("Arial", 14, "bold")
        )
        self.result_label.pack()

    def run_simulation(self):

        string = self.entry.get()

        for item in self.tree.get_children():
            self.tree.delete(item)

        log, result = self.pda.simulate(string)

        for row in log:
            self.tree.insert("", tk.END, values=row)

        if result == "ACCEPTED":
            self.result_label.config(
                text="✓ ACCEPTED",
                fg="green"
            )
        else:
            self.result_label.config(
                text="✗ REJECTED",
                fg="red"
            )


def main():

    root = tk.Tk()
    PDAApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
