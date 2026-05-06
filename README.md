# Excel to JSON Converter: Clinic Scoreboard

## How to Run
1. Install dependencies:  
   `pip install -r requirements.txt`
2. Ensure `scoreboard_test.xlsx` is in the same directory.
3. Run the script:  
   `python main.py`

## JSON Structure
I chose a **nested hierarchical shape**. This ensures that metrics like "Total Revenue" are grouped under "Financial," which makes the data more intuitive for both humans and LLMs.

**Example Snippet:**
```json
{
    "date": "2026-02-16",
    "categories": {
        "Financial": {
            "Total Revenue - All Services": 40454.28,
            "Theraguns Sold (#)": 5
        },
        "Marketing": {
            "Online Bookings Via Jane": 36
        }
    }
}
