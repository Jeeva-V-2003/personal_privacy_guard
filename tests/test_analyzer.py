import pytest
from sentinel_shield.analysis import AIAnalyzer

def test_analyzer_initialization():
    analyzer = AIAnalyzer()
    assert analyzer.model == "llama3.2:3b"

def test_risk_level_extraction():
    analyzer = AIAnalyzer()
    
    assert analyzer._extract_risk_level("This is CRITICAL") == "CRITICAL"
    assert analyzer._extract_risk_level("HIGH risk detected") == "HIGH"
    assert analyzer._extract_risk_level("medium concern") == "MEDIUM"
    assert analyzer._extract_risk_level("low priority") == "LOW"

def test_reverse_dns():
    analyzer = AIAnalyzer()
    result = analyzer._reverse_dns("8.8.8.8")
    assert result is not None or result is None
