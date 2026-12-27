from get_initial_candidate_list import get_inital_candidate_list


if __name__ == '__main__':
    initial_list_df = get_inital_candidate_list()
    print(len(initial_list_df.index),initial_list_df.head())

    initial_list_df.to_csv('./company_data/init_screen_test.csv')


