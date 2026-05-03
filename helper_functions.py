def get_age_group(age_value):
    if age_value <= 12:
        return "Child"
    if 12 < age_value <= 19:
        return "Teenager"
    if 19 < age_value:
        return "Adult"
    else:
        return "Unknown"
    

def prepare_titanic_data(dataframe, is_training_data=True):
    
    # create new feature
    dataframe["Age_Group"] = dataframe.Age.apply(get_age_group)
    
    # drop features that we are not going to use
    dataframe.drop(["Name", "Age", "Ticket", "Fare", "Cabin"], axis=1, inplace=True)
    
    # rename column "Parch" to "ParCh"
    dataframe.rename({"Parch": "ParCh"}, axis=1, inplace=True)
    
    # rearrange order of columns
    if is_training_data:
        dataframe = dataframe[["Sex", "Pclass", "Age_Group", "Embarked", "SibSp", "ParCh", "Survived"]]
    else:
        dataframe = dataframe[["Sex", "Pclass", "Age_Group", "Embarked", "SibSp", "ParCh"]]
    
    return dataframe


def encode_categorical_features(dataframe):
    
    dataframe.Age_Group = dataframe.Age_Group.replace({"Adult": 0, "Unknown": 1, "Teenager": 2, "Child": 3})
    dataframe.Embarked = dataframe.Embarked.replace({"S": 0, "C": 1, "Q": 2})
    dataframe.Sex = dataframe.Sex.replace({"male": 0, "female": 1})

    return dataframe


# Backward-compatible aliases
def create_age_groups(age):
    return get_age_group(age)


def prepare_data(df, train_set=True):
    return prepare_titanic_data(df, is_training_data=train_set)


def replace_strings(df):
    return encode_categorical_features(df)
