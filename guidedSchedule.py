class GuidedScheduler:
    def __init__(self, total_tasks, processors):
        self.remaining_tasks = total_tasks
        self.processors = processors

    def distribute(self):
        step = 1
        while self.remaining_tasks > 0:
            print(f"\nStep {step}: Remaining Tasks = {self.remaining_tasks}")
            
            chunk = max(self.remaining_tasks // self.processors, 1)
            print(f"Chunk size = {chunk}")

            for p in range(self.processors):
                if self.remaining_tasks <= 0:
                    break
                
                assigned = min(chunk, self.remaining_tasks)
                print(f"Processor P{p+1} gets {assigned} tasks")
                
                self.remaining_tasks -= assigned
            
            step += 1



total_tasks = 20
processors = 10

gs = GuidedScheduler(total_tasks, processors)
gs.distribute()