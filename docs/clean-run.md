# Clean-environment reproduction

On December 9, 2026, the checkpoint ZIP was extracted into a fresh directory and a new Python 3.12.14 virtual environment was created. Installing the bundled requirements with uv installed pandas 3.1.2 and Streamlit 1.68.0. The uv cache was set to a writable directory after the default cache produced an access error.

Streamlit AppTest loaded app.py from the extracted ZIP and reproduced the historical Defer recommendation and $104.81 base DCF. Checking the $80 scenario reproduced the 0.048% direct-position loss. The app completed both runs without an application exception. This was a local clean-environment run using the supplied data. It did not exercise the live Purdue API or verify post-trade AMZN return and volatility.
