CREATE DATABASE IF NOT EXISTS crypto_benchmark;
USE crypto_benchmark;

CREATE TABLE experiments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    input_selection VARCHAR(50) NOT NULL,
    repeats INT UNSIGNED NOT NULL,
    environment_json LONGTEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE benchmark_runs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    experiment_id INT NOT NULL,
    library VARCHAR(50) NOT NULL,
    algorithm VARCHAR(50) NOT NULL,
    category VARCHAR(20) NOT NULL,
    operation VARCHAR(20) NOT NULL,
    input_file_name VARCHAR(255) NOT NULL,
    input_file_size_bytes BIGINT UNSIGNED NOT NULL,
    run_index INT UNSIGNED NOT NULL,
    time_ms DOUBLE NOT NULL,
    memory_kb DOUBLE NOT NULL,
    throughput_mb_s DOUBLE NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_benchmark_runs_experiment
        FOREIGN KEY (experiment_id) REFERENCES experiments(id)
        ON DELETE CASCADE
);

CREATE INDEX idx_benchmark_runs_experiment_id
    ON benchmark_runs(experiment_id);

CREATE INDEX idx_benchmark_runs_main_lookup
    ON benchmark_runs(library, category, operation, input_file_size_bytes);