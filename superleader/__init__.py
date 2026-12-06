"""SuperLeader: the tools a lead agent uses to run a fleet of AI coding agents.

A task board holds the work; a lead wakes on a clock, reads what came in, ranks the open work by gain per cost, takes the
biggest item itself and hands the rest on with full briefs; a landing gate lands only checked work; a retro turns each
repeated fault into a check. Each module here is one of those tools, standard library only, each with its tests.
"""
__version__ = '0.1.0'
