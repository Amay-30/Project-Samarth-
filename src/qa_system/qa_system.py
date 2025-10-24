from .nlp_engine import NLPEngine
from .query_planner import QueryPlanner
from .answer_generator import AnswerGenerator
from src.data_integration.data_fetcher import DataFetcher
from src.data_integration.data_cleaner import DataCleaner
from src.data_integration.data_merger import DataMerger

class QASystem:
    def __init__(self, api_key=None):
        self.nlp = NLPEngine()
        self.fetcher = DataFetcher(api_key)
        self.cleaner = DataCleaner()
        self.merger = DataMerger()
        self.planner = QueryPlanner()
        self.generator = AnswerGenerator()

    def answer_question(self, question):
        entities = self.nlp.parse_question(question)
        query_plan = self.planner.plan_query(entities)
        agri_df = self.fetcher.fetch_agri_data(query_plan["agri_data"])
        climate_df = self.fetcher.fetch_climate_data(query_plan["climate_data"])
        agri_df = self.cleaner.clean_agri_data(agri_df)
        climate_df = self.cleaner.clean_climate_data(climate_df)
        data = self.merger.merge_data(agri_df, climate_df)
        answer = self.generator.generate_answer(data, entities)
        return answer
