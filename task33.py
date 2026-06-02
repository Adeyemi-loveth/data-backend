## Learn OOP deeply: write a DataPipeline class with methods for extract, transform, load. Use inheritance
import os
import csv
import json
from abc import ABC, abstractmethod
from datetime import datetime

class DataPipeline(ABC):
    def __init__(self, name):
        self.name = name
        self.raw_data = []
        self.cleaned_data = []
        self.log = []
    def record(self, msg):
        entry = f"[{datetime.now().strftime('%H:%M:%S')}] {self.name}: {msg}"
        self.log.append(entry)
        print(entry)
    @abstractmethod
    def extract(self):
        pass
    @abstractmethod
    def transform(self):
        pass
    @abstractmethod
    def load(self, destination):
        pass
    def run(self):
        self.record("pipeline started")
        self.extract()
        self.transform()
        self.load(destination=f"output {self.name}.json")
        self.record("pipeline finished")
        return self.cleaned_data



