use customer_shopping;
CREATE TABLE customer_shopping (
    CustomerID INT,
    Gender VARCHAR(10),
    Age INT,
    Category VARCHAR(50),
    PurchaseAmount FLOAT,
    PaymentMethod VARCHAR(20),
    City VARCHAR(50),
    PurchaseDate DATE
);
select * from customer_shopping;
INSERT INTO customer_shopping
VALUES (5001, 'Male', 22, 'Clothing', 4000, 'Cash', 'Hyderabad', '2026-01-03');
select * from customer_shopping;
INSERT INTO customer_shopping
VALUES (5002, 'Male', 22, 'Clothing', 4000, 'Cash', 'Hyderabad', '2026-01-03');
INSERT INTO customer_shopping
VALUES (5005
, 'Male', 22, 'Clothing', 4000, 'Cash', 'Hyderabad', '2026-01-03');
select * from customer_shopping;
