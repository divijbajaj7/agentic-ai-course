"""Numbers measured in the saved notebook runs (crewai 1.15.54, gpt-4.1-mini). Slides read them from here."""

S1 = {
    "seq_tokens": "2,630",
    "hier_tokens": "4,383",
    "hier_ratio": "1.7x",
    "visa_skip": "One run: the Visa Advisor answered Goa without calling check_visa",
    "sum_error": "One run: the summary said ₹15,590; the fields add up to ₹15,290",
}

S2 = {
    "A naive":   {"ok": 1, "tokens": 7186, "tools": 3, "per_turn": [3512, 1218, 1260, 1196],
                  "ok_by_turn": [1, 0, 0, 0],
                  "quote": "Turn 2, \"rather stay on the beach\": \"Please provide your origin and destination airports, "
                           "travel dates, passport country, preferred beach city, and your total budget.\""},
    "B history": {"ok": 2, "tokens": 18439, "tools": 13, "per_turn": [3293, 4494, 5121, 5531],
                  "ok_by_turn": [0, 1, 0, 1]},
    "C memory":  {"ok": 2, "tokens": 37473, "tools": 8, "per_turn": [6851, 7755, 11849, 11018],
                  "ok_by_turn": [0, 1, 0, 1],
                  "recalled": ["\"The traveller prefers to stay right on the beach... budget under ₹5,000.\"",
                               "\"The traveller chose Goa and a beach hotel for the trip.\"",
                               "\"The traveller's hotel stay is 3 nights, costing 13,200 INR.\"",
                               "8 facts like these, two near-duplicates, nothing marking which trip is current"],
                  "leak": "the stranger's reply did not mention Goa this time, but the store is shared"},
    "D flow":    {"ok": 4, "tokens": 11746, "tools": 10, "per_turn": [3330, 1959, 3178, 3279],
                  "ok_by_turn": [1, 1, 1, 1],
                  "routes": "trip_changed, hotel_changed, trip_changed, trip_changed"},
}
