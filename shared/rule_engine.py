from experta import *


class Animal(Fact):
    pass


def make_engine(engine_class):
    e = engine_class()
    e.reset()
    return e


def declare_facts(engine, **kwargs):
    engine.declare(Animal(**kwargs))
