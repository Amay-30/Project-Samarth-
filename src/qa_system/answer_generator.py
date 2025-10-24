class AnswerGenerator:
    @staticmethod
    def generate_answer(data, entities):
        if data.empty:
            return "No data found for the given query."

        answer = ""
        for metric in entities["metrics"]:
            if metric == "production":
                answer += f"Crop production data:\n"
                for _, row in data.iterrows():
                    answer += (
                        f"In {row['state']}, {row.get('district', 'N/A')} ({row['year']}): "
                        f"Crop production of {row.get('crop', 'N/A')} was {row.get('production', 'N/A')} units.\n"
                    )
            elif metric == "rainfall":
                answer += f"Rainfall data:\n"
                for _, row in data.iterrows():
                    answer += (
                        f"In {row['state']} ({row['year']}): "
                        f"Annual rainfall was {row.get('annual_rainfall', 'N/A')} mm.\n"
                    )

        if not answer:
            answer = "Based on the available data:\n"
            for _, row in data.iterrows():
                crop_production = row.get('production', 'N/A')
                rainfall = row.get('annual_rainfall', 'N/A')
                answer += (
                    f"In {row['state']}, {row.get('district', 'N/A')} ({row['year']}): "
                    f"Crop production of {row.get('crop', 'N/A')} was {crop_production} units, "
                    f"with annual rainfall of {rainfall} mm.\n"
                )

        print(f"Generated answer:\n{answer}")  # Debug line
        return answer
