class RequestTracer:
    def __init__(self):
        self.trace_data = []

    def start_trace(self, request_id):
        self.trace_data.append({"request_id": request_id, "start_time": time.time()})

    def end_trace(self, request_id):
        for data in self.trace_data:
            if data["request_id"] == request_id:
                data["end_time"] = time.time()
                break

    def get_trace_data(self, request_id):
        for data in self.trace_data:
            if data["request_id"] == request_id:
                return data

class RequestTracerManager:
    def __init__(self):
        self.tracers = {}

    def get_tracer(self, tracer_id):
        if tracer_id not in self.tracers:
            self.tracers[tracer_id] = RequestTracer()
        return self.tracers[tracer_id]

import time
import uuid

def generate_request_id():
    return str(uuid.uuid4())

class Request:
    def __init__(self, request_id):
        self.request_id = request_id
        self.tracer_manager = RequestTracerManager()

    def process(self):
        tracer = self.tracer_manager.get_tracer("default")
        tracer.start_trace(self.request_id)
        time.sleep(1)
        tracer.end_trace(self.request_id)
        print(tracer.get_trace_data(self.request_id))

def main():
    request_id = generate_request_id()
    request = Request(request_id)
    request.process()

if __name__ == "__main__":
    main()

class ComplexRequest:
    def __init__(self, request_id):
        self.request_id = request_id
        self.tracer_manager = RequestTracerManager()

    def process(self):
        tracer = self.tracer_manager.get_tracer("complex")
        tracer.start_trace(self.request_id)
        time.sleep(2)
        tracer.end_trace(self.request_id)
        print(tracer.get_trace_data(self.request_id))

def complex_main():
    request_id = generate_request_id()
    request = ComplexRequest(request_id)
    request.process()

if __name__ == "__main__":
    complex_main()