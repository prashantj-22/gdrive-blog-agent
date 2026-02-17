# OneOrigin's Security and Compliance Framework: A Comprehensive Overview

## Introduction: Setting the Stage for Security and Compliance

OneOrigin is dedicated to providing cutting-edge solutions while prioritizing the security and privacy of our users' data. In today's digital landscape, security and compliance are not merely optional add-ons, but essential pillars for any SaaS company. The increasing frequency of data breaches, coupled with stringent regulations like SOC 2, necessitate a robust security and compliance framework.

This blog post aims to provide a comprehensive overview of OneOrigin's approach to security and compliance. We will explore the key components of our framework, which include:

*   **Risk Management:** Identifying, assessing, and mitigating potential threats.
*   **Data Retention:** Establishing policies for secure data storage and disposal.
*   **Code of Conduct:** Defining ethical standards and expected behavior for all employees.
*   **Production Environment Documentation:** Maintaining detailed records of our infrastructure and systems.

By understanding these elements, you'll gain insight into how OneOrigin ensures the confidentiality, integrity, and availability of your data.

## Risk Management Framework: Identifying, Assessing, and Mitigating Risks

OneOrigin's Risk Management Framework provides a systematic approach to information security risk management. Its purpose is to identify, assess, treat, and monitor risks that could impact customer data and OneOrigin's operations. The framework's scope encompasses all aspects of the organization, ensuring comprehensive risk coverage.

Our risk assessment methodology begins with asset-based risk identification, pinpointing potential vulnerabilities associated with critical assets. We then conduct a thorough risk analysis and rating process to prioritize risks based on their potential impact and likelihood. A control assessment is performed to evaluate the effectiveness of existing safeguards.

The risk treatment framework offers several options: Mitigate (implement controls to reduce risk), Accept (acknowledge the risk and its potential impact), Monitor (observe the risk for changes), and Transfer (shift the risk to a third party, like insurance). Treatment decisions are guided by the risk level and business considerations.

Effective risk management requires clear roles and responsibilities. Executive Leadership provides oversight and sets the tone for risk awareness. Operational Risk Management, led by the IT and CloudOps Manager and Risk Owners, executes the risk management process. Support Functions, including HR and Administration, contribute to risk mitigation in their respective areas.

The risk management process includes annual comprehensive assessments, quarterly risk reviews, and event-driven updates to address emerging threats or changes in the environment. All identified risks, assessments, and treatment plans are documented and tracked in a Risk Register, which includes evidence collection to support findings. The Risk Management Framework is integrated with our SOC 2 compliance efforts, ensuring that our risk management practices align with industry standards and regulatory requirements.

![Risk Management Framework Diagram](images/risk_management_framework.png)
*OneOrigin's Risk Management Framework.*

## Data Retention Policy: Ensuring Data Integrity and Compliance

The Data Retention Policy at OneOrigin establishes standardized procedures for retaining, maintaining, and securely disposing of data. The policy's purpose is to ensure compliance with SOC 2 requirements and other applicable legal obligations. Objectives include minimizing risks, optimizing storage, building customer trust through responsible data stewardship, and ensuring consistent data handling across the organization.

This policy applies to all data collected, processed, and stored by OneOrigin, with clearly defined applicability and exclusions. It operates in conjunction with other policies, such as the Risk Management Framework and the Code of Conduct, to provide a comprehensive approach to data governance.

OneOrigin classifies data into the following categories:

*   **Customer Data:** Information provided by or generated about customers.
*   **System Data:** Data related to system operations and performance.
*   **Business Records:** Documents related to business operations, such as financial records.
*   **Operational Data:** Data generated during routine business processes.

Retention schedules vary depending on the data category. Customer data retention is defined based on legal and business requirements. System data is kept for a period necessary for monitoring and troubleshooting. Business records are retained per legal and auditing needs. Operational data retention is based on its ongoing utility.

Several roles are crucial to the data retention process. The Data Steward oversees the policy's implementation. The IT Operations Team handles the technical aspects of data retention and disposal. The Customer Success/Support Team manages customer data requests. All employees are responsible for adhering to the policy guidelines.

Implementation involves specific procedures for data retention, secure data disposal, and handling customer data requests, including data portability. Compliance activities include regular policy reviews and preparation for SOC 2 audits to ensure ongoing adherence to the established standards.

## Code of Conduct: Upholding Ethical Standards and Legal Compliance

OneOrigin's Code of Conduct (COC) serves as a guiding compass, designed to help employees navigate ethical dilemmas that may arise in the workplace. Its primary goal is to ensure that all operations are conducted ethically and in full compliance with all applicable laws and regulations.

The COC applies comprehensively to all individuals associated with OneOrigin, including employees, board members, and contractors. It sets clear expectations for behavior both within and outside the workplace during an individual's association with the company.

Key policy topics covered by the COC include strict adherence to legal requirements, diligent protection of company property, and the maintenance of the highest standards of professionalism. Employees are expected to avoid actions that could be perceived as offensive, disruptive, or harmful to the workplace environment.

Violations of the COC may result in disciplinary action, underscoring the importance of adhering to its principles. OneOrigin fosters a culture of open communication, encouraging employees to express their views freely while maintaining respect for colleagues.

Employees who seek clarification on the COC or need to report ethical concerns are encouraged to consult with the Human Resources (HR) department for guidance and support.

## Production Environment Documentation: Maintaining a Secure and Transparent Infrastructure

Thorough documentation of the production environment is crucial for maintaining a secure, efficient, and compliant infrastructure. Well-maintained documentation enables quick incident response, facilitates audits, and ensures consistent configurations across the environment.

![Production Environment Overview](images/production_environment_diagram.png)
*Overview of OneOrigin's Production Environment.*

Our production environment documentation contains key elements such as the AWS account number (607501192663), AWS region (N. Virginia, us-east-1), and CloudMap domain name (app.local). These details provide a foundational understanding of our infrastructure's location and configuration.

OneOrigin utilizes various domain URLs, each serving a specific purpose:

*   `api.airr.one`: API subdomain for backend services.
*   `airr.one`: Main domain for the dashboard and console.
*   `client.airr.one`: Client-specific dashboard and console access.
*   `ws.airr.one`: Used for web socket implementation.
*   `email.airr.one`: Subdomain dedicated to email services.

Application Load Balancer (ALB) rules govern how traffic is routed to different services. For example, traffic with a path pattern of `/*` and a host header of `ws.airr.one` is directed to the `airr-prod-notify-service`. Similarly, requests to `api.airr.one` with the `/auth/*` path are routed to the `airr-prod-auth-service`.

Secrets management is handled using Secrets Manager. This ensures that sensitive information is securely stored and accessed. Examples of secrets stored include `REDIS_URL`, `MONGO_URI`, Cognito credentials (`COGNITO_CLIENT_ID`, `COGNITO_CLIENT_SECRET`, `COGNITO_USER_POOL_ID`), and API keys for various services.

Regular updates and reviews of the production environment documentation are essential. This practice ensures that the information remains accurate and reflects the current state of the infrastructure.

## Integration and Compliance: A Holistic Approach

OneOrigin's security and compliance framework operates as an integrated ecosystem, ensuring a robust and holistic approach. The Risk Management Framework, Data Retention Policy, Code of Conduct, and Production Environment Documentation are designed to work in synergy, creating a comprehensive security and compliance posture.

For example, the Risk Management Framework identifies potential risks related to data retention. These risks are then directly addressed and mitigated by the specific guidelines outlined in the Data Retention Policy. Similarly, the Code of Conduct establishes the ethical standards expected of all employees, reinforcing the security measures detailed in other components of the framework. The Production Environment Documentation complements these policies by providing a clear and up-to-date record of our systems and infrastructure.

SOC 2 compliance is a central objective, and each component of our framework plays a crucial role in achieving and maintaining this certification. Our Risk Management Framework identifies and mitigates risks that could impact the security, availability, processing integrity, confidentiality, and privacy of customer data, all key tenets of SOC 2.

OneOrigin is committed to adapting its framework to meet evolving customer and regulatory requirements. Each component undergoes regular review and updates to ensure continuous improvement and alignment with the latest standards and best practices. This proactive approach ensures that our security and compliance measures remain effective and relevant.

![Security and Compliance Integration Diagram](images/security_compliance_integration.png)
*Integration of Security and Compliance Components.*

## Conclusion: OneOrigin's Commitment to Security and Compliance

OneOrigin is steadfast in its dedication to maintaining a robust security and compliance framework. This framework is not merely a set of policies but a living, evolving system designed to protect our customers' data and ensure the integrity of our operations.

The benefits of this comprehensive framework extend to all stakeholders. Customers gain the assurance of secure data handling and adherence to industry best practices. Stakeholders benefit from increased trust and confidence in OneOrigin's operations. Internally, the framework promotes a culture of security awareness and responsible data stewardship, minimizing potential risks.

We encourage you to delve deeper into OneOrigin's security practices. Should you have any questions or require further clarification, please do not hesitate to contact us.

Thank you for your time and interest in understanding OneOrigin's commitment to security and compliance. We are continuously working to improve and update our framework to address emerging threats and evolving compliance requirements.