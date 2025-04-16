#!/usr/bin/env python3
"""Convenience script to run the analysis from project root"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.main_analysis import main

if __name__ == "__main__":
    main()
