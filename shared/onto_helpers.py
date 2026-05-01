from owlready2 import *


def new_ontology(name="example"):
    return get_ontology(f"http://example.org/{name}.owl")


def run_reasoner(onto):
    with onto:
        sync_reasoner_pellet(
            infer_property_values=True,
            infer_data_property_values=False
        )
