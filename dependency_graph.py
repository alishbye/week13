import networkx as nx


def create_dependency_graph():

    G = nx.DiGraph()

    tasks = [
        "identify_student",
        "retrieve_transcript",
        "retrieve_course",
        "retrieve_policy",
        "check_prerequisites",
        "check_restrictions",
        "check_availability",
        "determine_eligibility",
        "generate_response"
    ]

    G.add_nodes_from(tasks)

    dependencies = [
        ("identify_student", "retrieve_transcript"),
        ("identify_student", "retrieve_course"),
        ("identify_student", "retrieve_policy"),

        ("retrieve_transcript", "check_prerequisites"),
        ("retrieve_course", "check_prerequisites"),

        ("retrieve_transcript", "check_restrictions"),
        ("retrieve_policy", "check_restrictions"),

        ("retrieve_course", "check_availability"),

        ("check_prerequisites", "determine_eligibility"),
        ("check_restrictions", "determine_eligibility"),
        ("check_availability", "determine_eligibility"),

        ("determine_eligibility", "generate_response")
    ]

    G.add_edges_from(dependencies)

    return G


def run_dag():

    G = create_dependency_graph()

    print("\n========== VALID DAG ==========")

    if nx.is_directed_acyclic_graph(G):

        print("Valid DAG: No cycles detected.")

        print("\nDAG Execution Order:")

        for task in nx.topological_sort(G):
            print(task)

        print("\nIndependent Tasks:")

        independent = [
          "retrieve_transcript",
          "retrieve_course",
          "retrieve_policy"
]

    print(independent)

    print("\n========== CYCLE DETECTION ==========")

    # Temporarily add incorrect dependency.

    G.add_edge(
        "check_prerequisites",
        "retrieve_transcript"
    )

    if not nx.is_directed_acyclic_graph(G):

        print("Cycle detected!")

        print("Detected cycle:", nx.find_cycle(G))

    # Remove incorrect dependency.

    G.remove_edge(
        "check_prerequisites",
        "retrieve_transcript"
    )

    print("\n========== CORRECTED DAG ==========")

    if nx.is_directed_acyclic_graph(G):

        print("Cycle removed successfully.")

        print("Valid DAG restored.")

        print(
            "Final Execution Order:",
            list(nx.topological_sort(G))
        )

    return G


if __name__ == "__main__":
    run_dag()