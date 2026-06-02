WITH HighPerformingSales AS (
    -- CTE: Summarize sales for every employee
    SELECT 
        EmployeeID, 
        DepartmentID, 
        SUM(SaleAmount) AS TotalEmployeeSales,
        COUNT(OrderID) AS OrderCount
    FROM Sales
    WHERE OrderDate >= '2023-01-01'
    GROUP BY EmployeeID, DepartmentID
)
SELECT 
    DepartmentID, 
    SUM(TotalEmployeeSales) AS DeptHighPerformerTotal,
    AVG(TotalEmployeeSales) AS AvgSalesPerEmployee
FROM HighPerformingSales
GROUP BY DepartmentID
HAVING SUM(TotalEmployeeSales) > (
    -- Subquery: Calculate global average of total sales across all departments
    SELECT AVG(TotalEmployeeSales) 
    FROM HighPerformingSales
)
ORDER BY DeptHighPerformerTotal DESC;

