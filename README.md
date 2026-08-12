# CSV Data Cleaner

A Python tool that cleans and organizes messy CSV data automatically.

## Features

- Removes duplicate records
- Handles missing email addresses
- Handles missing ages
- Standardizes names and cities
- Creates a cleaned CSV file
- Displays cleaning statistics

## How to Run

1. Install Python 3.13 or later.
2. Install pandas:
   `python -m pip install pandas`
3. Place your CSV file in the project folder.
4. Run:
   `python data_cleaner.py`
5. The cleaned file will be saved as `cleaned_data.csv`.

## Technologies Used

- Python
- Pandas
- CSV

## Project Structure

- `data_cleaner.py` — main Python program
- `messy_data.csv` — sample input
- `cleaned_data.csv` — cleaned output

## Future Improvements

- Add a graphical interface
- Allow users to choose different CSV files
- Add more cleaning options
- Export to Excel