# CampusGPT – Evaluation Report

## 1. Evaluation Overview

CampusGPT was evaluated using 25 questions based on the IIT Hyderabad Academic Handbook.

The evaluation dataset contained:
- 10 Easy questions
- 10 Hard questions
- 5 Unanswerable questions

Each response was manually evaluated for answer correctness, evidence correctness, and hallucination.

## 2. Evaluation Results

| Metric | Result |
|---|---:|
| Total Questions | 25 |
| Correct Answers | 20 |
| Incorrect Answers | 5 |
| Overall Accuracy | 80% |
| Hallucinations | 1 |
| Hallucination Rate | 4% |
| Average Response Time | 2.02 seconds |
| Peak Python Process Memory | 75.38 MB |

Accuracy = (20 / 25) × 100 = 80%

Hallucination Rate = (1 / 25) × 100 = 4%

## 3. Configuration Comparison

The original configuration was compared with a modified configuration.

| Parameter | Baseline (V1) | Modified (V3) |
|---|---:|---:|
| Chunk Size | 150 words | 100 words |
| Chunk Overlap | 30 words | 20 words |
| Average Response Time | 3.89 seconds | 2.02 seconds |
| Peak Python Memory | 43.46 MB | 75.38 MB |

The modified configuration achieved a lower average response time. However, Python memory usage increased. Smaller chunks can provide more focused information during retrieval, but may sometimes lose surrounding context.

This comparison evaluates the overall configurations and does not establish that chunk size alone caused the performance difference.

## 4. Three Worst Failure Cases and Proposed Fixes

### Failure 1: Short-Leave Procedure
- Problem: The system incorrectly refused to answer even though the handbook contained relevant information.
- Proposed Fix: Improve retrieval by identifying and retrieving the correct section of the handbook.

### Failure 2: Longer Medical Leave
- Problem: The system returned the medical-leave notification requirement instead of explaining the possible consequence of extended medical leave.
- Proposed Fix: Improve question-to-evidence matching and prioritize passages that directly answer the question.

### Failure 3: Academic Calendar and Undergraduate Vacation
- Problem: The system refused to answer even though the handbook explained that undergraduate students can avail winter and summer vacations according to the Academic Calendar.
- Proposed Fix: Improve evidence extraction and validation so that relevant information is not incorrectly rejected.

## 5. Conclusion

CampusGPT successfully demonstrated local document-based question answering using an open-source language model. The system achieved 80% overall accuracy with a 4% hallucination rate in the manual evaluation.

The evaluation also identified areas for improvement in retrieval accuracy, evidence selection, and answer validation.