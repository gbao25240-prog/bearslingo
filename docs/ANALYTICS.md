# Analytics & Personalization
- Study time: the client pings every 30 s on study pages while visible and active; the server credits real gaps up to 45 s.
- Streak: consecutive local days with any recorded activity or 60 s of study.
- Accuracy: correct / total over reviews, quizzes, listening, reading, writing (form checks) and placement. Speaking is self-rated and excluded.
- Skill status: fewer than 5 questions = insufficient, below 70% = weak, 80% or more = strong.
- Recommendations (rule based, each with a reason): due words, weakest skill, untested skill, daily goal, placement.
- Limitations: no time data before this release; history is loaded in full per request (add SQL aggregation when it grows).
- API: POST /api/v1/analytics/ping {tz}, GET /api/v1/analytics?tz=
