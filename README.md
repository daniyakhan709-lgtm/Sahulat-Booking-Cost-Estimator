# Sahulat – Booking Cost Estimator

## Project Overview

Sahulat is a proposed Pakistani super app designed to make everyday services easier to access.

This project focuses on a Booking Cost Estimator that helps customers explore service prices, create bookings, view existing bookings, and cancel reservations with applicable cancellation fees.

## Project Objectives

- Display available services and their PKR price ranges.
- Allow customers to create bookings.
- Store booking information in CSV files.
- Allow customers to view and cancel bookings.
- Calculate cancellation fees according to the cancellation policy.
- Handle invalid inputs and file errors.

## Main Features

1. **View Services:** Explore 17 available services and their price ranges.
2. **Add Booking:** Create a booking by entering customer and service details.
3. **View Bookings:** Display previously saved booking records.
4. **Cancel Booking:** Cancel an existing booking and calculate the applicable fee.
5. **Data Storage:** Save and load booking records using CSV files.
6. **Input Validation:** Handle invalid entries and prevent incorrect bookings.

## Technologies Used

- Python 3
- CSV file handling
- Jupyter Notebook

## Project Files

| File | Description |
|---|---|
| `Sahulat_Booking.ipynb` | Main project notebook |
| `services.csv` | Available services and price ranges |
| `my_bookings.csv` | Saved booking records |

*Note: `my_bookings.csv` is created automatically if it does not already exist.*

## How to Run

1. Install Python 3 and Jupyter Notebook.
2. Place the notebook and `services.csv` in the project folder.
3. Open the notebook in Jupyter.
4. Run the notebook cells in order.
5. Use the menu to access the available features.

## Testing

The project was tested using the following scenarios:

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Normal booking | Booking should be created and saved. | Booking B001 was created successfully. | PASS |
| Invalid service ID | Invalid ID should be rejected and requested again. | Invalid ID was rejected. | PASS |
| Cancellation | Booking should be cancelled with the applicable fee. | Booking B001 was cancelled with PKR 0 fee. | PASS |

## Future Improvements

- Develop a simple web interface.
- Add Urdu and English language support.
- Introduce an AI-powered assistant.
- Add online payment functionality.

## AI Tools Declaration

AI assistance was used for project planning, learning support, troubleshooting, and documentation.

All submitted functionality should be understood and explained by the project participant.

## Conclusion

Sahulat – Booking Cost Estimator provides a simple way to manage everyday service bookings, estimate prices, and handle cancellations.

The project demonstrates the use of Python fundamentals and CSV file handling to solve a practical problem.
