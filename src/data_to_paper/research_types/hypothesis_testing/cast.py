import importlib

from data_to_paper.base_cast import Agent, ThemedAgentMixin, validate_theme

from .env import THEME_NAME

# load theme:
theme = importlib.import_module(f'data_to_paper.research_types.themes.{THEME_NAME}')


class ScientificAgent(ThemedAgentMixin, Agent):
    Performer = 'Performer'
    Director = 'Director'
    DataExplorer = 'DataExplorer'
    GoalReviewer = 'GoalReviewer'
    # DataPreprocessor = 'DataPreprocessor'
    PlanReviewer = 'PlanReviewer'
    Debugger = 'Debugger'
    InterpretationReviewer = 'InterpretationReviewer'
    Writer = 'Writer'
    CitationExpert = 'CitationExpert'
    # TableExpert = 'TableExpert'


AGENTS_TO_CONVERSATION_NAMES = {
    ScientificAgent.Performer: None,
    ScientificAgent.Director: 'get data',
    ScientificAgent.DataExplorer: 'explore data',
    # ScientificAgent.DataPreprocessor: 'preprocess data',
    ScientificAgent.GoalReviewer: 'review goal',
    ScientificAgent.PlanReviewer: 'review plan',
    ScientificAgent.Debugger: 'debug',
    ScientificAgent.InterpretationReviewer: 'interpretation',
    ScientificAgent.Writer: 'write paper',
    ScientificAgent.CitationExpert: 'add citations',
    # ScientificAgent.TableExpert: 'add tables',
}
ScientificAgent.conversation_names = AGENTS_TO_CONVERSATION_NAMES
ScientificAgent.theme = theme

validate_theme(ScientificAgent)
