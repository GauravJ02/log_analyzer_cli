class LogAnalyzerError(Exception):
    pass

class FileNotFoundError(LogAnalyzerError):
    pass

class InvalidLogLevelError(LogAnalyzerError):
    pass

class InvalidDateFormatError(LogAnalyzerError):
    pass

class MalformedLineError(LogAnalyzerError):
    pass