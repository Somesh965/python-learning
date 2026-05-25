'''Show how abstraction helps switch databases without rewriting main code.
15. Design a class ReportGenerator (abstract) with:
• load_data()
• process()
• export()
Implement:
• PDFReport
• ExcelReport
Demonstrate how abstraction enforces a multi-step structure.'''


from abc import ABC,abstractmethod
class Reportgenerator(ABC):
    @abstractmethod
    def load_data(self):
        pass
    @abstractmethod
    def process(self):
        pass
    @abstractmethod
    def export(self):
        pass
class PDFReport(Reportgenerator):
    def load_data(self):
        print("Data loaded")
    def process(self):
        print("processing done")
    def export(self):
        print("PDF export")
