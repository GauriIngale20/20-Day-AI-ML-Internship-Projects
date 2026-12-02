import time


def test_api_response_latency(client, sample_image):
    """Measure API response latency over multiple requests."""

    latencies = []

    for i in range(10):
        start_time = time.perf_counter()

        response = client.post(
            "/predict",
            files={
                "file": (
                    f"sample_{i}.jpg",
                    sample_image,
                    "image/jpeg"
                )
            }
        )

        end_time = time.perf_counter()

        assert response.status_code == 200

        latency_ms = (end_time - start_time) * 1000
        latencies.append(latency_ms)

    average_latency = sum(latencies) / len(latencies)

    print("\n========== API PERFORMANCE REPORT ==========")
    print(f"Total Requests   : {len(latencies)}")
    print(f"Minimum Latency  : {min(latencies):.2f} ms")
    print(f"Maximum Latency  : {max(latencies):.2f} ms")
    print(f"Average Latency  : {average_latency:.2f} ms")
    print("============================================")

    assert average_latency > 0
