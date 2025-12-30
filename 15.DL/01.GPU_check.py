import tensorflow as tf
gpus = tf.config.list_physical_devices('GPU')

if gpus:
    for gpu in gpus:
        tf.config.experimental.set_memory_growth(gpu, True)
    print("[INFO] GPU가 감지되었습니다.")
else:
    print("[INFO] GPU를 찾을 수 없습니다. CPU로 진행합니다.")