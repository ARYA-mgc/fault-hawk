import time
import multiprocessing
import threading
import sys
import os

from config import POLLING_RATE_MS
from sensors.data_acquisition import SensorManager
from signal_processing.kalman_filter import KalmanFilter1D
from signal_processing.fft_analyzer import FFTAnalyzer
from signal_processing.normalizer import ZScoreNormalizer
from ai_engine.inference import RealTimeInference
from recovery.action_manager import ActionManager
from storage.db_manager import DatabaseManager
from watchdog import WatchdogPinger

def ai_inference_process(data_queue, result_queue):
    """
    Runs in a separate process to bypass GIL for heavy CPU tasks.
    (FFT + TFLite Inference)
    """
    print("[AI PROCESS] Started.")
    import numpy as np # import inside process
    fft_analyzer = FFTAnalyzer()
    normalizer = ZScoreNormalizer()
    ai_engine = RealTimeInference()
    
    # Dummy fit for normalizer just to avoid NoneType errors in sim
    dummy_data = np.random.normal(0, 1, (10, 69))
    normalizer.fit(dummy_data)
    
    while True:
        sensor_data = data_queue.get()
        if sensor_data == "STOP":
            break
            
        t0 = time.time()
        vib_signal = sensor_data["vibration"]
        lf_data = sensor_data["lf"]
        
        # 1. FFT
        fft_mags = fft_analyzer.compute(vib_signal)
        
        # 2. Compile Feature Vector
        features = np.concatenate([
            fft_mags, 
            [lf_data['temperature_main'], lf_data['current_draw'], lf_data['pressure_sys'], lf_data['voltage_sys'], lf_data['humidity']]
        ])
        
        # 3. Normalize
        norm_features = normalizer.transform(features)
        
        # 4. Inference (LSTM expects 3D shape)
        final_score = ai_engine.predict(norm_features.reshape(1, 1, -1))
        
        result_queue.put({
            "score": final_score,
            "lf": lf_data
        })

def io_orchestrator(data_queue, result_queue):
    """
    Runs in the main process thread. Handles fast I/O (I2C, GPIO, SQLite).
    """
    print("[IO THREAD] Started.")
    sensor_manager = SensorManager()
    kalman = KalmanFilter1D()
    recovery = ActionManager()
    db = DatabaseManager()
    wd = WatchdogPinger()
    
    poll_seconds = POLLING_RATE_MS / 1000.0
    
    try:
        while True:
            loop_start = time.time()
            
            # T=0ms: Read Sensors
            lf_data = sensor_manager.read_all()
            vib_signal = sensor_manager.read_vibration()
            
            # T=10ms: Kalman Filter on a critical sensor (e.g., current)
            lf_data['current_draw'] = kalman.update(lf_data['current_draw'])
            
            # Send to AI process
            if not data_queue.full():
                data_queue.put({"vibration": vib_signal, "lf": lf_data})
                
            # T=35ms: Check if AI has a result
            if not result_queue.empty():
                ai_result = result_queue.get()
                score = ai_result["score"]
                lf = ai_result["lf"]
                
                # Severity Engine
                action = recovery.evaluate_score(score)
                
                # Print Status
                sys.stdout.write(f"\r[STATUS] Score: {score:.4f} | Action: {action} | Temp: {lf['temperature_main']:.1f}C   ")
                sys.stdout.flush()
                
                # T=40ms: SQLite Log
                if action != "NORMAL":
                    db.log_fault(score, action, lf)
                    
            # Watchdog ping
            wd.ping()
            
            # Maintain strict polling rate
            elapsed = time.time() - loop_start
            sleep_time = max(0, poll_seconds - elapsed)
            time.sleep(sleep_time)
            
    except KeyboardInterrupt:
        print("\n[SYSTEM] Shutting down...")
        data_queue.put("STOP")
        wd.close()
        
if __name__ == "__main__":
    print("=========================================================")
    print(" Advanced Military-Grade Fault Detection Architecture    ")
    print("=========================================================")
    
    data_queue = multiprocessing.Queue(maxsize=5)
    result_queue = multiprocessing.Queue(maxsize=5)
    
    ai_process = multiprocessing.Process(target=ai_inference_process, args=(data_queue, result_queue))
    ai_process.start()
    
    io_orchestrator(data_queue, result_queue)
    
    ai_process.join()
