# data_cleaner.py - Data Cleaning and Transformation Module
"""
This module handles:
1. Data cleaning and preprocessing
2. Hospital data transformation
3. Feature engineering
4. Data quality checks
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class HospitalDataCleaner:
    """Clean and transform hospital data for benchmarking"""
    
    def __init__(self):
        self.hospitals = [
            'Apollo Hospitals Delhi', 'Fortis Healthcare Mumbai', 
            'Max Super Speciality Delhi', 'Medanta The Medicity Gurgaon',
            'AIIMS Delhi', 'Kokilaben Hospital Mumbai',
            'Manipal Hospitals Bangalore', 'Sir Ganga Ram Delhi',
            'Christian Medical College Vellore', 'Ruby Hall Clinic Pune',
            'KIMS Hospitals Hyderabad', 'Jaslok Hospital Mumbai',
            'Sanjay Gandhi PGIMS Lucknow', 'Sri Ramachandra Chennai',
            'Artemis Hospitals Gurgaon', 'Narayana Health Bangalore',
            'Columbia Asia Bangalore', 'Sakra World Hospital Bangalore',
            'BLK Super Speciality Delhi', 'Wockhardt Hospitals Mumbai'
        ]
        
        self.states = {
            'Delhi': ['Apollo Hospitals Delhi', 'Max Super Speciality Delhi', 
                     'AIIMS Delhi', 'Sir Ganga Ram Delhi', 'BLK Super Speciality Delhi'],
            'Maharashtra': ['Fortis Healthcare Mumbai', 'Kokilaben Hospital Mumbai',
                           'Jaslok Hospital Mumbai', 'Wockhardt Hospitals Mumbai'],
            'Karnataka': ['Manipal Hospitals Bangalore', 'Narayana Health Bangalore',
                         'Columbia Asia Bangalore', 'Sakra World Hospital Bangalore'],
            'Tamil Nadu': ['Christian Medical College Vellore', 'Sri Ramachandra Chennai'],
            'Uttar Pradesh': ['Sanjay Gandhi PGIMS Lucknow'],
            'Telangana': ['KIMS Hospitals Hyderabad'],
            'Haryana': ['Medanta The Medicity Gurgaon', 'Artemis Hospitals Gurgaon'],
            'Maharashtra': ['Ruby Hall Clinic Pune']
        }
    
    def generate_hospital_data(self, years=[2021, 2022, 2023]):
        """
        Generate comprehensive hospital benchmarking data
        """
        print("🏥 Generating Hospital Benchmarking Dataset...")
        
        data = []
        hospital_id = 1
        
        for hospital in self.hospitals:
            # Determine hospital tier and base metrics
            if 'Apollo' in hospital or 'AIIMS' in hospital or 'Medanta' in hospital:
                tier = 'Premium'
                base_beds = np.random.randint(800, 1500)
                base_patients = np.random.randint(20000, 40000)
                digital_base = np.random.uniform(60, 85)
            elif 'Fortis' in hospital or 'Max' in hospital or 'Manipal' in hospital:
                tier = 'Advanced'
                base_beds = np.random.randint(500, 1000)
                base_patients = np.random.randint(15000, 30000)
                digital_base = np.random.uniform(50, 75)
            else:
                tier = 'Standard'
                base_beds = np.random.randint(200, 600)
                base_patients = np.random.randint(8000, 20000)
                digital_base = np.random.uniform(40, 65)
            
            # Determine state
            state = 'Delhi'  # default
            for st, hospitals_list in self.states.items():
                if hospital in hospitals_list:
                    state = st
                    break
            
            for year in years:
                # Progressive growth each year
                growth = 1 + (year - 2021) * 0.12
                
                beds = int(base_beds * growth)
                patients_treated = int(base_patients * growth)
                
                # Calculate realistic metrics
                occupancy_rate = np.random.uniform(75, 95)
                avg_stay = np.random.uniform(3, 7)
                
                # Digital adoption increases each year
                digital_pct = min(98, digital_base + (year - 2021) * 10)
                
                # Performance metrics (correlated with digital adoption)
                satisfaction_base = 75 + (digital_pct / 100 * 20)
                patient_satisfaction = min(98, np.random.uniform(satisfaction_base - 5, satisfaction_base + 5))
                
                # Readmission rate decreases with better digital systems
                readmission_base = 10 - (digital_pct / 100 * 7)
                readmission_rate = max(1, np.random.uniform(readmission_base - 2, readmission_base + 2))
                
                # Surgery success increases with better systems
                surgery_base = 85 + (digital_pct / 100 * 13)
                surgery_success_rate = min(99.5, np.random.uniform(surgery_base - 3, surgery_base + 3))
                
                # Financial metrics
                cost_per_patient = np.random.uniform(50000, 120000)
                operating_expense = patients_treated * cost_per_patient
                revenue = operating_expense * np.random.uniform(1.1, 1.3)
                profit_margin = np.random.uniform(8, 25)
                
                # Staff metrics
                doctors = int(beds * np.random.uniform(0.2, 0.35))
                nurses = int(beds * np.random.uniform(0.8, 1.2))
                
                # Digital components breakdown
                emr_adoption = digital_pct * np.random.uniform(0.9, 1.0)
                telemedicine = digital_pct * np.random.uniform(0.7, 0.9)
                ai_analytics = digital_pct * np.random.uniform(0.5, 0.8)
                mobile_app = digital_pct * np.random.uniform(0.6, 0.95)
                
                data.append({
                    'hospital_id': hospital_id,
                    'hospital_name': hospital,
                    'state': state,
                    'tier': tier,
                    'year': year,
                    'doctors': doctors,
                    'nurses': nurses,
                    'beds': beds,
                    'patients_treated': patients_treated,
                    'bed_occupancy_rate': round(occupancy_rate, 1),
                    'avg_length_of_stay': round(avg_stay, 1),
                    'digital_records_pct': round(digital_pct, 1),
                    'emr_adoption': round(emr_adoption, 1),
                    'telemedicine_usage': round(telemedicine, 1),
                    'ai_analytics': round(ai_analytics, 1),
                    'mobile_app': round(mobile_app, 1),
                    'patient_satisfaction': round(patient_satisfaction, 1),
                    'readmission_rate': round(readmission_rate, 1),
                    'surgery_success_rate': round(surgery_success_rate, 1),
                    'operating_expense': round(operating_expense, 2),
                    'annual_revenue': round(revenue, 2),
                    'profit_margin': round(profit_margin, 1),
                    'revenue_per_bed': round(revenue / beds, 2),
                    'patients_per_doctor': round(patients_treated / doctors, 1) if doctors > 0 else 0
                })
            hospital_id += 1
        
        df = pd.DataFrame(data)
        
        # Add calculated metrics
        df['total_staff'] = df['doctors'] + df['nurses']
        df['staff_to_bed_ratio'] = round(df['total_staff'] / df['beds'], 2)
        df['digital_maturity'] = pd.cut(df['digital_records_pct'],
                                       bins=[0, 40, 70, 90, 100],
                                       labels=['Low', 'Medium', 'High', 'Advanced'])
        
        # Calculate efficiency score
        df['efficiency_score'] = round(
            (df['bed_occupancy_rate'] * 0.3 +
             df['patient_satisfaction'] * 0.3 +
             df['surgery_success_rate'] * 0.2 +
             (100 - df['readmission_rate'] * 10) * 0.2) / 100 * 100, 1
        )
        
        print(f"✅ Generated {len(df)} records for {len(self.hospitals)} hospitals")
        print(f"📅 Years: {years[0]} to {years[-1]}")
        
        return df
    
    def clean_and_validate(self, df):
        """
        Clean and validate the dataset
        """
        print("\n🔧 Cleaning and Validating Data...")
        
        # Check for missing values
        missing_values = df.isnull().sum()
        if missing_values.any():
            print(f"⚠️  Missing values found: {missing_values[missing_values > 0].to_dict()}")
            # Fill missing values
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
        
        # Validate ranges
        validations = {
            'bed_occupancy_rate': (0, 100),
            'digital_records_pct': (0, 100),
            'patient_satisfaction': (0, 100),
            'surgery_success_rate': (0, 100),
            'readmission_rate': (0, 20)
        }
        
        for col, (min_val, max_val) in validations.items():
            if col in df.columns:
                outliers = df[(df[col] < min_val) | (df[col] > max_val)]
                if len(outliers) > 0:
                    print(f"⚠️  {col}: {len(outliers)} values outside range ({min_val}-{max_val})")
                    df[col] = df[col].clip(min_val, max_val)
        
        # Remove duplicates
        initial_rows = len(df)
        df = df.drop_duplicates()
        duplicates_removed = initial_rows - len(df)
        if duplicates_removed > 0:
            print(f"🧹 Removed {duplicates_removed} duplicate rows")
        
        # Sort data
        df = df.sort_values(['hospital_id', 'year'])
        
        print("✅ Data cleaning completed successfully!")
        return df
    
    def save_dataset(self, df, filename='hospital_benchmarking_data.csv'):
        """
        Save the cleaned dataset
        """
        df.to_csv(filename, index=False)
        print(f"💾 Dataset saved as: {filename}")
        print(f"📊 Total records: {len(df)}")
        print(f"🏥 Unique hospitals: {df['hospital_name'].nunique()}")
        
        # Display summary statistics
        print("\n📈 Summary Statistics:")
        print("="*50)
        key_metrics = ['digital_records_pct', 'bed_occupancy_rate', 
                      'patient_satisfaction', 'surgery_success_rate']
        
        for metric in key_metrics:
            if metric in df.columns:
                avg = df[metric].mean()
                std = df[metric].std()
                print(f"{metric.replace('_', ' ').title():25} | Avg: {avg:.1f} | Std: {std:.1f}")
        
        return filename
    
    def load_dataset(self, filename='hospital_benchmarking_data.csv'):
        """
        Load existing dataset
        """
        try:
            df = pd.read_csv(filename)
            print(f"📂 Loaded dataset from {filename}")
            print(f"📊 Records: {len(df)}, Hospitals: {df['hospital_name'].nunique()}")
            return df
        except FileNotFoundError:
            print(f"❌ File {filename} not found. Generating new dataset...")
            return self.generate_hospital_data()


def main():
    """Main function to run data generation"""
    print("="*60)
    print("HOSPITAL DATA CLEANING & TRANSFORMATION MODULE")
    print("="*60)
    
    cleaner = HospitalDataCleaner()
    
    # Generate or load data
    df = cleaner.load_dataset()
    
    # Clean and validate
    df = cleaner.clean_and_validate(df)
    
    # Save cleaned data
    cleaner.save_dataset(df)
    
    # Display sample
    print("\n" + "="*60)
    print("SAMPLE DATA (First 5 rows):")
    print("="*60)
    print(df[['hospital_name', 'year', 'beds', 'digital_records_pct', 
              'bed_occupancy_rate', 'patient_satisfaction']].head())
    
    # Digital transformation analysis
    print("\n" + "="*60)
    print("DIGITAL TRANSFORMATION INSIGHTS:")
    print("="*60)
    
    # By tier
    digital_by_tier = df.groupby('tier')['digital_records_pct'].agg(['mean', 'min', 'max']).round(1)
    print("\nDigital Adoption by Hospital Tier:")
    print(digital_by_tier)
    
    # By state
    digital_by_state = df.groupby('state')['digital_records_pct'].mean().sort_values(ascending=False).round(1)
    print("\nDigital Adoption by State (Top 5):")
    print(digital_by_state.head())
    
    # Trend analysis
    yearly_trend = df.groupby('year')['digital_records_pct'].mean().round(1)
    print("\nYearly Digital Adoption Trend:")
    print(yearly_trend)
    
    return df


if __name__ == "__main__":
    df = main()
