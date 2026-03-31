package com.detector.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;
import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class AnalyzeResponse {

    private String username;
    private String prediction;
    private double confidence;
    private List<String> reasons;
    private Map<String, Object> metrics;
}
