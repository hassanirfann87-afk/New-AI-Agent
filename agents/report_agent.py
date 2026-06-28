from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import json
import os
import re


class ReportAgent:

    def clean_text_for_pdf(self, text: str) -> str:
        text = re.sub(r'#+\s*', '', text)
        text = re.sub(r'^>\s*', '', text, flags=re.MULTILINE)
        text = re.sub(r'\|.*\|', '', text)
        text = re.sub(r'---+', '', text)

        text = text.replace("<br/>", "\n")

        text = text.encode(
            "ascii",
            "ignore"
        ).decode("ascii")

        return text

    def create_pdf(self, data_package: dict, target_path: str):
        os.makedirs(os.path.dirname(target_path), exist_ok=True)

        doc = SimpleDocTemplate(
            target_path,
            pagesize=letter
        )

        styles = getSampleStyleSheet()
        story = []

        story.append(
            Paragraph(
                "AI Talent Lens Evaluation Report",
                styles["Title"]
            )
        )

        story.append(Spacer(1, 20))

        ats = data_package.get("ats")

        story.append(
            Paragraph(
                f"Overall ATS Score: {ats.score}/100",
                styles["Heading2"]
            )
        )

        story.append(Spacer(1, 10))

        matched = (
            ", ".join(ats.matched_skills)
            if ats.matched_skills
            else "None"
        )

        missing = (
            ", ".join(ats.missing_skills)
            if ats.missing_skills
            else "None"
        )

        story.append(
            Paragraph(
                "Matched Profile Capabilities:",
                styles["Heading3"]
            )
        )

        story.append(
            Paragraph(
                matched,
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 12))

        story.append(
            Paragraph(
                "Critical Skill Shortages:",
                styles["Heading3"]
            )
        )

        story.append(
            Paragraph(
                missing,
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 15))

        story.append(
            Paragraph(
                "Strategic Upskilling Roadmap:",
                styles["Heading2"]
            )
        )

        roadmap_text = data_package.get(
            "roadmap",
            ""
        )

        roadmap_text = self.clean_text_for_pdf(
            roadmap_text
        )

        for line in roadmap_text.split("\n"):
            line = line.strip()

            if not line:
                continue

            story.append(
                Paragraph(
                    line,
                    styles["Normal"]
                )
            )

            story.append(
                Spacer(1, 4)
            )

        doc.build(story)

        return target_path

    def create_json(
        self,
        data_package: dict,
        target_path: str
    ):
        os.makedirs(
            os.path.dirname(target_path),
            exist_ok=True
        )

        serializable_data = {
            "score": data_package["ats"].score,
            "matched_skills": data_package["ats"].matched_skills,
            "missing_skills": data_package["ats"].missing_skills,
            "roadmap": data_package["roadmap"]
        }

        with open(
            target_path,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                serializable_data,
                file,
                indent=4
            )

        return target_path

    def create_txt(
        self,
        data_package: dict,
        target_path: str
    ):
        os.makedirs(
            os.path.dirname(target_path),
            exist_ok=True
        )

        with open(
            target_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                f"AI TALENT LENS SCORE: {data_package['ats'].score}\n"
            )

            file.write(
                f"MATCHED: {', '.join(data_package['ats'].matched_skills)}\n\n"
            )

            file.write(
                f"MISSING: {', '.join(data_package['ats'].missing_skills)}\n\n"
            )

            file.write(
                f"ROADMAP:\n{data_package['roadmap']}"
            )

        return target_path