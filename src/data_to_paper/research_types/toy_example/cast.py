import importlib

from data_to_paper.base_cast import Agent, ThemedAgentMixin, validate_theme

from .env import THEME_NAME

# load theme:
theme = importlib.import_module(f'data_to_paper.research_types.themes.{THEME_NAME}')


class DemoAgent(ThemedAgentMixin, Agent):
    Performer = 'Performer'
    Director = 'Director'
    Debugger = 'Debugger'
    Writer = 'Writer'


AGENTS_TO_CONVERSATION_NAMES = {
    DemoAgent.Performer: None,
    DemoAgent.Director: 'get data',
    DemoAgent.Debugger: 'debug',
    DemoAgent.Writer: 'write paper',
}
DemoAgent.conversation_names = AGENTS_TO_CONVERSATION_NAMES
DemoAgent.theme = theme

validate_theme(DemoAgent)
