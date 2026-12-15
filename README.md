# BloomyLilies — Online Beauty Website

## What the system does
A layered web application where customers browse makeup brands and categories, view shades and prices, place or cancel orders, and check order status.

## Architecture
Three-layer architecture:
- Presentation layer — views / UI
- Business logic layer — services
- Model domain layer — data models (e.g. Order.py)

## How to install
git clone https://github.com/kurdaeman-a/lilies.git
cd lilies
pip install -r requirements.txt

## How to run
python Order.py

## How to test
python -m unittest discover tests
