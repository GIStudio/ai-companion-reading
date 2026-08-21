#!/usr/bin/env python3
"""Generate a compact 2-page mini academic paper for companion-mode eval."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

styles = getSampleStyleSheet()
title_s = ParagraphStyle("T", parent=styles["Title"], fontSize=14, spaceAfter=6)
au_s = ParagraphStyle("A", parent=styles["Normal"], fontSize=9, alignment=1, spaceAfter=10)
h_s = ParagraphStyle("H", parent=styles["Heading2"], fontSize=11, spaceBefore=8, spaceAfter=4)
b_s = ParagraphStyle("B", parent=styles["BodyText"], fontSize=9.5, leading=13)

doc = SimpleDocTemplate("/Users/shiqi/Coding/ai-companion-reading-workspace/sample_paper.pdf",
                        pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                        topMargin=1.8*cm, bottomMargin=1.8*cm)
story = [
    Paragraph("Spatiotemporal Foundation Models for Urban Sensing: A Case Study of Crowd Flow Prediction", title_s),
    Paragraph("Lin Zhao, Mei Chen, Hao Wang — Department of Urban Informatics, Example University", au_s),
    Paragraph("Abstract", h_s),
    Paragraph("Urban sensors now record millions of mobility events per hour. Existing deep forecasting models are trained from scratch for each city, which is sample-inefficient and fails to transfer across cities. We propose UrbanFM, a spatiotemporal foundation model pre-trained on crowd-flow data from 12 cities and fine-tuned per target city. UrbanFM encodes check-in events into a unified spatiotemporal token grid and learns a masked-token objective over that grid. Experiments on 6 unseen cities show that fine-tuning UrbanFM requires only 10% of the training data of a from-scratch ST-ResNet to reach the same MAE, and it reduces average MAE by 18% when trained on the same budget.", b_s),
    Paragraph("1. Introduction", h_s),
    Paragraph("Predicting crowd flows is central to urban management: transit scheduling, emergency response, and retail planning all depend on knowing where people will be. The dominant paradigm is per-city supervised learning: a model such as ST-ResNet is trained on one city\u2019s historical flow grids and then deployed in that city. This paradigm has two well-known weaknesses. First, data-hungry models require months of observations; a newly built district or a city that has just installed sensors has almost no training history. Second, each city is treated as an isolated problem, so knowledge accumulated in one city is discarded when the next city is modeled.", b_s),
    Paragraph("Foundation models offer a different route. Instead of learning a task per city, they learn general representations of urban dynamics from many cities, then adapt to a target city with a small amount of fine-tuning data. The key design question is what tokenization makes urban signals reusable across cities. Our answer is the spatiotemporal token grid: each token aggregates the check-in counts of one 500m\u00d7500m cell over one hour, normalized by the cell\u2019s baseline volume. This normalization is what lets the model treat a megacity and a small town as the same kind of signal.", b_s),
    Paragraph("2. Method", h_s),
    Paragraph("UrbanFM has three components. (1) Tokenizer: raw events are binned into a spatiotemporal token grid G of shape (T, H, W), where T is the number of hourly steps and H\u00d7W is the spatial grid, normalized by baseline volume per cell. (2) Encoder: a masked autoencoder over G is trained with a 30% masking ratio; the objective is to reconstruct masked tokens from the unmasked ones, which forces the encoder to capture spatial correlation and temporal periodicity rather than memorize raw counts. (3) Decoder: a lightweight prediction head that maps encoded tokens to future flow grids.", b_s),
    Paragraph("Pre-training uses crowd-flow data from 12 cities over 18 months. Fine-tuning replaces only the prediction head, or optionally unfreezes the last two encoder layers. The design rationale is that periodicity (daily and weekly rhythms) and spatial autocorrelation are universal properties of human mobility, while the prediction head encodes city-specific demand levels.", b_s),
    Paragraph("3. Experiments", h_s),
    Paragraph("We evaluate on 6 unseen cities with two settings: (a) limited data, where the target city provides only 10% of its training history; (b) full budget, where the same number of training samples as from-scratch baselines is used. Baselines are ST-ResNet and DeepSTN. Under setting (a), UrbanFM\u2019s MAE is 21.4, versus 33.7 for ST-ResNet, and UrbanFM reaches ST-ResNet\u2019s full-data MAE with 10% of the data. Under setting (b), UrbanFM improves average MAE by 18% over the best baseline. Ablations show that removing baseline normalization raises MAE by 9%, and removing the masking objective raises MAE by 12%. Figure 1 reports per-city MAE for both settings.", b_s),
    Paragraph("4. Conclusion", h_s),
    Paragraph("We showed that a spatiotemporal foundation model pretrained on many cities transfers to unseen cities with far less data. The two design choices that matter are baseline-volume normalization and the masked-token objective. Limitations: the model is evaluated on check-in data only; integrating GPS trajectories and POI semantics is left to future work.", b_s),
]
doc.build(story)
print("PDF written")
