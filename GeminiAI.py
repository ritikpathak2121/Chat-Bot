import google.generativeai as genai

genai.configure(api_key="AIzaSyBzSKWfWwvB9KkXcFdq3w2hrS0ftbrV_hQ")

model = genai.GenerativeModel("gemini-2.5-flash")
response = model.generate_content("Who is MS Dhoni?")
print("\nAnswer:", response.text)
