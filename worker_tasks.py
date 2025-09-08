"""
Worker tasks for RQ processing
"""
import sys
import os

# Add current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

from retrieval_phase import process_query

def process_query_task(query):
    """Wrapper function for RQ to process queries"""
    return process_query(query)
